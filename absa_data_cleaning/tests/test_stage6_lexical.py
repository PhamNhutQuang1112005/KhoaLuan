import pandas as pd

from transforms.stage6_lexical import (
    SOURCE_ROW_COL,
    SUSPECT_TOKENS_COL,
    TOKEN_DETAIL_COL,
    annotate_suggestions,
    build_token_stats,
    classify_token,
    list_nonstandard_token_reviews,
    token_frequency_table,
    vote_suggestion,
)

C = "Nội dung tự do"


def test_list_nonstandard_tokens():
    texts = ["hàng đẹp lắm"] * 5 + ["Hàng ko đẹp, iphone 200k", "hang dep ship nhanh", "con mèo còn đẹp lắm", "nhaa", "ngừi bán nhanh"]
    df = pd.DataFrame({C: texts + [None]})
    stats = build_token_stats(df[C].dropna())
    out = list_nonstandard_token_reviews(df, stats)
    assert out.index.tolist() == [5, 6, 8, 9]  # 'con': 'còn' không gấp >= 3 lần 'con' -> bỏ qua
    assert out[SOURCE_ROW_COL].tolist() == [7, 8, 10, 11]
    assert list(out.columns[:4]) == [SOURCE_ROW_COL, C, SUSPECT_TOKENS_COL, TOKEN_DETAIL_COL]
    assert out[SUSPECT_TOKENS_COL].tolist() == ["ko, iphone, 200k", "hang, dep, ship", "nhaa", "ngừi"]
    assert out[TOKEN_DETAIL_COL].iloc[2] == "nhaa [ngoài từ điển]"  # 'nha' quá hiếm: không gợi ý lặp
    assert out[TOKEN_DETAIL_COL].iloc[3] == "ngừi [âm tiết lạ (ngoài vi_VN.dic)]"  # đúng luật ghép vần nhưng không có thật
    assert out[TOKEN_DETAIL_COL].iloc[0] == "ko -> không [teencode/viết tắt]; iphone [ngoài từ điển]; 200k [lẫn chữ số]"
    assert out[TOKEN_DETAIL_COL].iloc[1].startswith("hang -> hàng [thiếu/sai dấu]; dep -> đẹp [teencode/viết tắt]")
    assert df[C].iloc[5] == "Hàng ko đẹp, iphone 200k"  # không sửa câu

    freq = token_frequency_table({"ao": out}, stats)
    assert freq.set_index("Token").loc["hang", "Gợi ý luật"] == "hàng"
    assert freq["Số câu"].tolist() == [1] * 8


def test_vote_and_annotate():
    assert vote_suggestion({"luật": "nhé / nhà", "ViLexNorm": "nhà", "bmd1905": ""}) == ("nhà", 2)
    assert vote_suggestion({"model dấu": "giữ nguyên", "luật": "còn"}) == ("giữ nguyên", 1)  # hoà: nguồn đầu thắng
    assert vote_suggestion({"luật": ""}) == ("", 0)
    assert vote_suggestion({"model dấu": "giữ nguyên", "luật": "mình", "ViLexNorm": "mình"}, "model dấu") == ("giữ nguyên", 1)

    df = pd.DataFrame({C: ["hàng đẹp lắm"] * 5 + ["giao hang nhanh, sale rùi"]})
    stats = build_token_stats(df[C])
    assert classify_token("sale", stats) == ("tiếng Anh", "")
    out = annotate_suggestions(list_nonstandard_token_reviews(df, stats), stats, {"model dấu": [{"hang": "hàng"}]})
    assert out[TOKEN_DETAIL_COL].iloc[0] == (
        "hang -> hàng [thiếu/sai dấu] (2/2: model dấu=hàng; luật=hàng) | sale [tiếng Anh]"
        " | rùi -> rồi [teencode/viết tắt] (2/2: luật=rồi; ViLexNorm=rồi)"
    )
    freq = token_frequency_table({"ao": out}, stats, {"ao": {"model dấu": [{"hang": "hàng"}]}}).set_index("Token")
    assert freq.loc["hang", ["Gợi ý đồng thuận", "Số nguồn đồng ý", "Gợi ý model dấu"]].tolist() == ["hàng", 2, "hàng (1)"]


def test_row_replacements_and_apply():
    from transforms.stage6_lexical import apply_replacements, criteria_columns, format_replaced, row_replacements

    df = pd.DataFrame({C: ["hàng đẹp lắm"] * 5 + ["Ko tốt, giao hang nhanh, sale shop, qua đẹp, 200 k, đường may, ntn"]})
    stats = build_token_stats(df[C])
    suspect = list_nonstandard_token_reviews(df, stats)
    ctx = {"model dấu": [{"hang": "hàng", "qua": "giữ nguyên"}]}
    (repl,) = row_replacements(suspect, stats, ctx, min_restorations=1)
    assert repl["ko"] == "không" and repl["hang"] == "hàng"  # >= 2 phiếu
    assert repl["ntn"] == "như thế nào"  # 1 phiếu nhưng là mục từ điển teencode, không phải âm tiết thật
    assert not {"shop", "sale", "qua", "may"} & set(repl)  # từ mượn bảo vệ / không gợi ý / model giữ nguyên / NO_AUTO_REPLACE
    text = df[C].iloc[5]
    new, applied = apply_replacements(text, {**repl, "k": "không"})
    assert new == "Không tốt, giao hàng nhanh, sale shop, qua đẹp, 200 k, đường may, như thế nào"  # giữ hoa đầu câu, '200 k' không đổi
    assert format_replaced(applied) == "ko -> không; hang -> hàng; ntn -> như thế nào"
    assert len(row_replacements(suspect, stats, ctx, min_votes=1, min_restorations=1)[0]) > len(repl)
    assert "hang" not in row_replacements(suspect, stats, ctx)[0]  # mặc định cần >= 2 từ khôi phục dấu trong câu

    cols = pd.DataFrame({C: ["x"], "Chất liệu": ["vải"], "emojis": [None], "text_norm": ["x"], "Tiêu chí đánh giá": ["a: b"]})
    assert criteria_columns(cols) == ["Chất liệu"]


def test_apply_replacements_keeps_fixed_phrases():
    from transforms.stage6_lexical import apply_replacements

    new, _ = apply_replacements("sài ổn, ở Sài Gòn rẻ hơn; chat gpt ok, chat luong tot", {"sài": "xài", "chat": "chất"})
    assert new == "xài ổn, ở Sài Gòn rẻ hơn; chat gpt ok, chất luong tot"


def test_vilexnorm_tie_prefers_rule_candidate():
    from transforms.stage6_lexical import SOURCE_VILEXNORM, _ordered_sources

    assert _ordered_sources("teencode/viết tắt", "sản phẩm", "sp", {})[SOURCE_VILEXNORM] == "sản phẩm"


def test_single_source_and_context_guards():
    from transforms.stage6_lexical import _safe_typo, apply_replacements, is_protected_token

    assert _safe_typo("mỏnh", "mỏng") and _safe_typo("chât", "chất") and _safe_typo("đẹpw", "đẹp")
    assert not _safe_typo("sước", "nước") and not _safe_typo("mược", "được") and not _safe_typo("sạc", "sạch")
    assert is_protected_token("shop") and is_protected_token("size") and not is_protected_token("sp")
    new, applied = apply_replacements(
        "Tr ơi đẹp v, giá 7 tr, máy B tốt, b nào cần, 5 v :v, nhan xu, anh shipper",
        {"tr": "trời", "v": "vậy", "b": "bạn", "nhan": "nhân", "anh": "ảnh"},
    )
    assert new == "Trời ơi đẹp vậy, giá 7 triệu, máy B tốt, bạn nào cần, 5 v :v, nhận xu, anh shipper"
    assert applied["tr"] == "trời / triệu"


def test_slang_and_protected_tokens():
    from transforms.stage6_lexical import PROTECTED_TOKENS_COL, mark_protected_tokens, normalize_slang_text

    assert normalize_slang_text("Xịn sò, đỉnh của chóp, okla, xịn")[0] == "Xịn xò, đỉnh, ok, xịn"
    out = mark_protected_tokens(pd.DataFrame({C: ["ship nhanh, size M, sp ok"]}))
    assert out[PROTECTED_TOKENS_COL].iloc[0] == "ship, size"


def test_manual_decisions_phrases_and_ambiguous_listing():
    from transforms.stage6_lexical import (
        ambiguous_occurrences, apply_manual_decisions, apply_phrase_teencode, parse_token_detail,
    )

    # duyệt tay theo (token, lần): lần 2 của 'qua' -> 'quá', lần 1 xác nhận giữ nguyên
    new, applied = apply_manual_decisions("mua qua mạng, giao qua nhanh", {("qua", 1): "giữ nguyên", ("qua", 2): "quá"})
    assert new == "mua qua mạng, giao quá nhanh" and applied == [("qua", "giữ nguyên"), ("qua", "quá")]
    # cụm teencode áp trước khi tách token; 'như c' (dễ nhầm 'giống như C') bị bỏ qua
    assert apply_phrase_teencode("Nên mua nha m.n, giống như C")[0] == "Nên mua nha mọi người, giống như C"
    detail = parse_token_detail("qua -> quá [thiếu/sai dấu] (1/2: model dấu=quá; luật=quá) | shop [tiếng Anh]")
    occ = ambiguous_occurrences("giao qua nhanh, shop ok, 200 qua", detail)
    assert [(t, k) for t, k, *_ in occ] == [("qua", 1)]  # 'shop' được bảo vệ, 'qua' sau số bị bỏ


def test_write_excel_replaces_file(tmp_path):
    from dataio.excel_writer import write_excel

    path = tmp_path / "a.xlsx"
    write_excel(pd.DataFrame({"x": [1]}), path)
    write_excel(pd.DataFrame({"x": [2]}), path)
    assert pd.read_excel(path)["x"].tolist() == [2] and not list(tmp_path.glob("~tmp_*"))


def test_criteria_columns_skip_cleaned_and_normalized_columns():
    from transforms.stage6_lexical import CLEANED_SUFFIX, criteria_columns

    cols = pd.DataFrame({C: ["x"], "Chất liệu": ["vải"], "Chất liệu (đã làm sạch)": ["vải"], "Chất liệu" + CLEANED_SUFFIX: ["vải"]})
    assert criteria_columns(cols) == ["Chất liệu"]


def test_protected_tokens_include_criteria_columns():
    from transforms.stage6_lexical import PROTECTED_TOKENS_COL, mark_protected_tokens

    df = pd.DataFrame({C: ["ship nhanh"], "Size": ["size M, ship"], "Màu": [None]})
    out = mark_protected_tokens(df, C, ["Size", "Màu"])
    assert out[PROTECTED_TOKENS_COL].iloc[0] == "ship, size"
