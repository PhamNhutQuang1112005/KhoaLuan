"""Dựng HAT-ABSA taxonomy v1.0 từ hat_nodes.py: kiểm tra cấu trúc (HAT-01..09), thống kê từ khoá, xuất xlsx + json.

Chạy:  python taxonomy/build_hat.py   (từ thư mục absa_data_cleaning)
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from hat_nodes import DATE, TREES, VERSION  # noqa: E402

# Ví dụ lấy nguyên văn từ 'Nội dung chuẩn hoá'; build sẽ assert từng câu có trong dữ liệu.
EXAMPLES = {
    "GENERAL": ["Sản phẩm ổn, chưa dùng nên chưa biết độ bền như thế nào."],
    "SP_CHATLUONG": ["Bung chỉ, rách từa lưa. Tệ", "Đường chỉ còn chưa cụt hết, chất lượng kém"],
    "SP_DUNGMOTA": ["Sản phẩm giống như hình, đang test xem thế nào…sẽ ủng hộ shop thêm",
                    "Ảnh với hình không giống nhau, nói chung là không quá tệ nhưng không ưng",
                    "Hàng chuẩn chính hãng ngon nhé"],
    "SP_DOBEN": ["Xài rất tốt bền vải dày"],
    "SP_THIETKE": ["Đầm đẹp ghê luôn rất_thích", "Sản phẩm rất đẹp mọi người ủng hộ nhé"],
    "SP_GIA": ["giá tốt deal hời nên mua nha mọi người", "với mức giá thì quần khá ổn"],
    "NB_TUVAN": ["dịch vụ tư vấn khách hàng chậm chạp tệ", "Đồ ok, shop tư vấn rất chu đáo"],
    "NB_HAUMAI": ["Máy trôi bảo hành 2 tháng.", "Giao thiếu khẩu trang được hoàn tiền khẩu trang"],
    "NB_DONGGOI": ["Hàng của china, shop đóng gói cẩn thận",
                   "đóng gói chưa kĩ với có phần sơ xài nên phần viền nón bị bè ra"],
    "NB_QUATANG": ["Mua đồng hồ được tặng thêm tai nghe. cảm ơn shop",
                   "tôi không hề nhận được phần quà tặng kèm như ở trên đơn hàng lúc mua ?"],
    "NB_SAIHANG": ["giao sai, tôi đặt 5 trắng 5 đen mà?", "Giao thiếu miếng hít",
                   "Mình đặt màu xanh đậm nhưng shop lại giao nhầm màu đen"],
    "VC_GIAOHANG": ["Thời gian giao hàng khá là nhanh.",
                    "Giao nhanh lắm chưa đầy 1 tuần là tui nhận được váy rồi"],
    "ELEC_PIN": ["Hàng chắc nhưng sạc chậm chứ không nhanh. Độ hít cũng không đạt. Nhanh hết pin"],
    "ELEC_MANHINH": ["Màn hình loạn không bấm được"],
    "ELEC_HIEUNANG": ["Tuyệt cà là vời, mượt đét", "Không nên mua máy dùng được 3 ngày bị đơ máy luôn"],
    "ELEC_AMTHANH": ["Ok nhưng bật chống ồn lạ thấy bị hơi ù tai", "Tai phải không có chống ồn"],
    "ELEC_KETNOI": ["Kết nối với laptop thì hơi lâu chút nha pass thì cũng ổn nếu chung huawai thì connect nhanh"],
    "ELEC_TINHNANG": ["Sản phẩm tuyệt vời đo sức khỏe tương đối tốt khả năng tương thích cao",
                      "Đồng hồ thêm tính năng nghe gọi nữa là ok."],
    "ELEC_THOAIMAI": ["Xài ok, nhưng cầm tay hơi nặng", "Giảm căng thẳng: đeo vào lâu vẫn đau tai như in ears"],
    "FASH_KICHCO": ["Quần ống rộng. Chắc giảm 1 size sẽ đỡ rộng hơn.",
                    "M55 vừa luôn ai thích mặc bó người thì giảm size"],
    "FASH_CHATLIEU": ["Tất đểu. Vải mỏng, bí, đi chân sẽ bị mùi hôi",
                      "Lần trước mua tất hãng này khá ok. Tất dày êm. Giờ mua lại tất mỏng vậy. Chán"],
}

SPECIAL = [
    ("GENERAL", "Nhãn trong tập nhãn (is_assignable=True)", "Chỉ khi không xác định được khía cạnh cụ thể. Không gán cùng GENERAL với khía cạnh cho cùng một ý kiến."),
    ("TẬP NHÃN RỖNG", "Kết quả hợp lệ, không phải lỗi", "Đánh giá không có ý kiến về khía cạnh nào (ví dụ chỉ có câu mẫu 'hình ảnh mang tính chất nhận xu', hoặc nội dung trống: 486 dòng thời trang, 601 dòng điện tử có 'Nội dung chuẩn hoá' trống)."),
    ("OUT_OF_TAXONOMY", "Cờ, không thuộc tập nhãn", "Có ý kiến về khía cạnh nằm ngoài taxonomy. Thống kê như chỉ số độ phủ; không tự động sửa taxonomy (mục 6.1)."),
    ("MƠ HỒ", "Không ép nhãn", "Bằng chứng ngữ nghĩa không đủ thì không gán (mục 4); ghi lại để xét trong thí điểm."),
]

OPEN = [
    ("Tầng của nút gán nhãn", "ĐỀ XUẤT: nút lá (is_assignable=True), độ sâu 3-4 tuỳ nhánh; nút cha chỉ tổng hợp. Cần bạn chốt (Phụ lục A)."),
    ("Cùng hạng mục vừa khen vừa chê", "Chưa chốt: thuộc hướng dẫn gán nhãn (Guideline), không thuộc taxonomy."),
    ("Định nghĩa nhãn trung tính", "Chưa chốt: thuộc hướng dẫn gán nhãn."),
    ("Ngưỡng tối thiểu số lượt gán mỗi nút", "Điền sau khi chạy mẫu thử. Cột 'cần_xét' chỉ là cờ tham khảo (<30 theo từ khoá)."),
    ("Độ phủ thật / κ", "Chưa đo: số liệu từ khoá chỉ là ước lượng thô (trùng lặp, nhiễu). Cần thí điểm 500 mẫu phân tầng."),
    ("Nút đã cân nhắc nhưng chưa đưa vào v1.0", "ELEC_CAMERA: chỉ ~2 đánh giá thật nhắc camera. SP_DOBEN giữ nhưng hiếm: đa số chỉ 'hy vọng bền/chưa biết' (không phải ý kiến). Đường may -> gộp vào SP_CHATLUONG; Màu sắc -> gộp vào SP_THIETKE (HAT mục 4: chỉ tách khi có căn cứ)."),
]
RARE = 30  # ponytail: cờ tham khảo, ngưỡng thật điền sau thí điểm


def validate(nodes):
    ids = [n["aspect_id"] for n in nodes]
    by = {n["aspect_id"]: n for n in nodes}
    assert len(ids) == len(set(ids)), "aspect_id trùng"
    roots = [n for n in nodes if n["parent_id"] is None]
    assert len(roots) == 1, "HAT-01: phải có đúng 1 gốc"

    def anc(i):
        out = []
        while by[i]["parent_id"]:
            i = by[i]["parent_id"]
            assert i in by, f"cha không tồn tại: {i}"
            assert i not in out, "HAT-06: chu trình"
            out.append(i)
        return out

    for n in nodes:
        a = anc(n["aspect_id"])
        if n["scope"] == "universal":  # HAT-09
            assert all(by[x]["scope"] == "universal" for x in a), f"HAT-09: {n['aspect_id']}"
        for c, _ in n["confusable_with"]:
            assert c in by, f"confusable_with không tồn tại: {c}"
        if n["is_assignable"] and n["aspect_id"] != "GENERAL":
            assert n["definition"] and n["in_scope"] and n["out_of_scope"], n["aspect_id"]
    asg = [i for i in ids if by[i]["is_assignable"]]
    for i in asg:  # HAT-07
        assert not set(anc(i)) & set(asg), f"HAT-07: {i}"
    return by


def main():
    stats, out = {}, {}
    norm = lambda x: re.sub(r"\s+", " ", x).strip()
    corpus = {norm(x) for g in TREES for x in pd.read_excel(f"data/final/{g}_final.xlsx")["Nội dung chuẩn hoá"].dropna().astype(str)}
    for g, nodes in TREES.items():
        by = validate(nodes)
        d = pd.read_excel(f"data/final/{g}_final.xlsx")
        t = d["Nội dung chuẩn hoá"].fillna("").astype(str)
        low = t.str.lower()
        rows = []
        for n in nodes:
            r = {k: v for k, v in n.items() if k not in ("confusable_with", "aliases")}
            r["confusable_with"] = " || ".join(f"{c}: {rule}" for c, rule in n["confusable_with"])
            r["aliases"] = ", ".join(n["aliases"])
            pos = EXAMPLES.get(n["aspect_id"], [])
            for p in pos:
                assert norm(p) in corpus, f"ví dụ không có trong dữ liệu: {p}"
            r["positive_examples"] = " || ".join(pos)
            neg = []
            for c, _ in n["confusable_with"]:
                if EXAMPLES.get(c):
                    neg.append(f"[{c}] {EXAMPLES[c][0]}")
            r["negative_examples"] = " || ".join(neg)
            if n["is_assignable"] and n["aliases"] and n["aspect_id"] != "GENERAL":
                rx = "|".join(r"(?<!\w)" + re.escape(a) for a in n["aliases"])
                m = low.str.contains(rx, regex=True)
                r["so_mau_tu_khoa"] = int(m.sum())
                for p in sorted(d["product"].unique()):
                    r[f"tu_khoa_{p}"] = int((m & (d["product"] == p)).sum())
                r["cần_xét"] = "x" if m.sum() < RARE else ""
            rows.append(r)
        df = pd.DataFrame(rows)
        stats[g] = df
        out[g] = {"version": VERSION, "date": DATE, "nodes": nodes}
    # nút chung phải giống nhau ở hai ngành (HAT-09/11, mục 7)
    cols = lambda g: [n for n in TREES[g] if n["scope"] == "universal"]
    assert cols("do_dien_tu") == cols("thoi_trang"), "nút chung khác nhau giữa hai ngành"

    with pd.ExcelWriter(f"taxonomy/HAT_taxonomy_v{VERSION}.xlsx") as xw:
        stats["do_dien_tu"].to_excel(xw, sheet_name="Điện tử", index=False)
        stats["thoi_trang"].to_excel(xw, sheet_name="Thời trang", index=False)
        pd.DataFrame(SPECIAL, columns=["nhãn", "loại", "quy tắc"]).to_excel(xw, sheet_name="Nhãn đặc biệt", index=False)
        pd.DataFrame(OPEN, columns=["hạng mục", "trạng thái"]).to_excel(xw, sheet_name="Việc còn mở", index=False)
    with open(f"taxonomy/HAT_taxonomy_v{VERSION}.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    for g, df in stats.items():
        a = df[df.is_assignable]
        print(g, "nút:", len(df), "nút gán nhãn:", len(a), "| chung:", (a.scope == "universal").sum())


if __name__ == "__main__":
    main()
