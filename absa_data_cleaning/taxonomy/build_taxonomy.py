"""Dựng Hierarchical Aspect Taxonomy (mỗi nhóm hàng 1 cây) -> taxonomy/aspect_taxonomy.xlsx + .json"""
import json
import pandas as pd

# nhóm -> {Tầng1: {Tầng2(aspect): [cột nguồn = Tầng3]}}
TREES = {
    "thoi_trang": {
        "Universal": {
            "Đúng mô tả": ["Đúng với mô tả"],
            "Đánh giá chung sản phẩm": ["Sản phẩm"],
            "Độ bền": ["Độ bền"],
        },
        "Thời trang": {
            "Chất liệu": ["Chất liệu", "Vải", "Vật liệu", "Mềm mại"],
            "Màu sắc": ["Màu sắc"],
            "Kích cỡ & Vừa vặn": ["Kích cỡ", "Kích thước", "Độ vừa vặn", "Độ dài", "Độ rộng"],
            "Kiểu dáng": ["Kiểu dáng", "Form dáng", "Đường nét"],
            "Đường may": ["Đường may"],
        },
    },
    "do_dien_tu": {
        "Universal": {
            "Đúng mô tả": ["Đúng với mô tả"],
            "Chất lượng chung": ["Chất lượng sản phẩm", "Chất lượng", "Sản phẩm"],
            "Độ bền": ["Độ bền"],
            "Thiết kế & Ngoại hình": ["Thiết kế", "Ngoại hình", "Màu sắc", "Chất liệu", "Kích thước", "Độ hoàn thiện"],
        },
        "Điện tử": {
            "Hiệu năng": ["Hiệu năng", "Hiệu suất", "Độ mượt"],
            "Màn hình": ["Màn hình", "Độ phân giải", "Độ sáng", "Độ sáng màn hình"],
            "Pin & Sạc": ["Dung lượng pin", "Thời lượng pin", "Chất lượng pin", "Dung lượng", "Thay pin",
                          "Tốc độ sạc", "Sạc nhanh", "Công suất"],
            "Âm thanh & Chống ồn": ["Âm thanh", "Chống ồn"],
            "Tính năng": ["Tính năng nổi bật", "Tính năng", "Chức năng", "Chính xác", "Theo dõi sức khỏe",
                          "Kết nối", "Giao diện"],
            "Thoải mái & Đeo": ["Độ thoải mái", "Đệm", "Dây đeo", "Độ nhẹ", "Độ nặng nhẹ"],
        },
    },
}
SHEET = {"thoi_trang": "Thời trang", "do_dien_tu": "Đồ điện tử"}
RARE = 30  # ponytail: ngưỡng cố định, <30 mẫu coi là hiếm -> cân nhắc gộp/bỏ khi gán nhãn

if __name__ == "__main__":
    out = {}
    with pd.ExcelWriter("taxonomy/aspect_taxonomy.xlsx") as xw:
        for g, tree in TREES.items():
            d = pd.read_excel(f"data/final/{g}_final.xlsx")
            used = {c for t in tree.values() for cs in t.values() for c in cs}
            miss = {c[:-len(" (chuẩn hoá)")] for c in d.columns if c.endswith("(chuẩn hoá)")} - used
            assert not miss, (g, miss)
            rows = []
            for l1, aspects in tree.items():
                for l2, cols in aspects.items():
                    for c in cols:
                        s = d[c + " (chuẩn hoá)"].dropna().astype(str).str.strip()
                        s = s[s != ""]
                        rows.append({"Tầng 1": l1, "Tầng 2 (Aspect)": l2, "Tầng 3 (cột nguồn)": c,
                                     "Số mẫu": len(s), "Hiếm": "x" if len(s) < RARE else "",
                                     "Giá trị phổ biến": " | ".join(s.value_counts().head(3).index)})
            df = pd.DataFrame(rows)
            df.to_excel(xw, sheet_name=SHEET[g], index=False)
            out[g] = tree
    json.dump(out, open("taxonomy/aspect_taxonomy.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
