"""
scripts/report_row_counts.py — Giai đoạn 0 (kế hoạch): bảng log số dòng sau MỖI bước của mọi
giai đoạn, đọc thẳng từ các file checkpoint đã ghi (data/interim/v*/, data/processed/), nên luôn
khớp dữ liệu thật. Ghi ra logs/row_counts.xlsx (sheet 'theo_buoc': 1 dòng / (file, bước), cột
'Số dòng', 'Bị loại' so với bước trước; sheet 'tong_hop': bảng rộng file x bước + dòng Tổng) —
dùng trực tiếp cho phần mô tả dataset trong luận văn.

Chạy sau scripts/run_stage7.py:
    python scripts/report_row_counts.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.stdout.reconfigure(encoding="utf-8")

import pandas as pd

from config.settings import DATA_INTERIM_DIR, DATA_PROCESSED_DIR, DATA_RAW_DIR, LOGS_DIR, PRODUCT_FILES

I = DATA_INTERIM_DIR
# (giai đoạn, bước, mẫu đường dẫn theo tên sản phẩm) — đúng thứ tự chạy
STEPS = [
    ("raw", "data/raw", lambda n: DATA_RAW_DIR / PRODUCT_FILES[n]),
    ("v0_raw", "gán review_id", lambda n: I / "v0_raw" / f"{n}_step0_stage0_assign_review_id.xlsx"),
    ("v1_structured", "B1 lệch cột", lambda n: I / "v1_structured" / f"{n}_step1_stage1_fix_field_misalignment.xlsx"),
    ("v1_structured", "B2 dòng trống", lambda n: I / "v1_structured" / f"{n}_step2_stage1_drop_empty_rows.xlsx"),
    ("v1_structured", "B4 tách tiêu chí", lambda n: I / "v1_structured" / f"{n}_step4_stage1_split_merged_fields.xlsx"),
    ("v2_normalized", "B17 text_norm", lambda n: I / "v2_normalized" / f"{n}_step17_stage2_add_text_norm.xlsx"),
    ("v3_filtered", "B8a trùng chính xác", lambda n: I / "v3_filtered" / f"{n}_step8a_stage3_drop_exact_duplicates.xlsx"),
    ("v3_filtered", "B21a trùng giữa file", lambda n: I / "v3_filtered" / f"{n}_step21a_stage3_drop_cross_file_duplicates.xlsx"),
    ("v3_filtered", "B5 chỉ emoji/ký tự", lambda n: I / "v3_filtered" / f"{n}_step5_stage3_drop_emoji_special_only.xlsx"),
    ("v3_filtered", "B7 URL/spam", lambda n: I / "v3_filtered" / f"{n}_step7_stage3_filter_url_spam.xlsx"),
    ("v3_filtered", "B19 không phải tiếng Việt", lambda n: I / "v3_filtered" / f"{n}_step19_stage3_filter_non_vietnamese.xlsx"),
    ("v4_char_cleaned", "B13-17 nhiễu ký tự", lambda n: I / "v4_char_cleaned" / f"{n}_step17_stage4_refresh_text_norm.xlsx"),
    ("v5_length_filtered", "B6 review ngắn", lambda n: I / "v5_length_filtered" / f"{n}_step6_stage5_filter_short_reviews.xlsx"),
    ("v6_lexical", "B9-20 chuẩn hoá từ vựng", lambda n: I / "v6_lexical" / f"{n}_stage6_corrected.xlsx"),
    ("v7_final", "B8b gần trùng trong file", lambda n: I / "v7_final" / f"{n}_step8b_stage7_filter_near_duplicates.xlsx"),
    ("v7_final", "B21b gần trùng giữa file", lambda n: I / "v7_final" / f"{n}_step21b_stage7_filter_cross_file_duplicates.xlsx"),
    ("v7_final", "B24 kiểm tra cuối", lambda n: DATA_PROCESSED_DIR / f"{n}_step24_stage7_final_check.xlsx"),
]


def main() -> None:
    rows = []
    for name in PRODUCT_FILES:
        prev = None
        for stage, step, path in STEPS:
            p = path(name)
            n = len(pd.read_excel(p, usecols=[0])) if p.exists() else None
            rows.append({"File": name, "Giai đoạn": stage, "Bước": step, "Số dòng": n,
                         "Bị loại": (prev - n) if prev is not None and n is not None else None})
            prev = n if n is not None else prev
    long = pd.DataFrame(rows)
    wide = long.pivot(index="File", columns="Bước", values="Số dòng")[[s for _, s, _ in STEPS]]
    wide.loc["Tổng"] = wide.sum()
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    out = LOGS_DIR / "row_counts.xlsx"
    with pd.ExcelWriter(out) as xw:
        long.to_excel(xw, sheet_name="theo_buoc", index=False)
        wide.to_excel(xw, sheet_name="tong_hop")
    print(wide.T.to_string())
    print(f"\n-> {out}")


if __name__ == "__main__":
    main()
