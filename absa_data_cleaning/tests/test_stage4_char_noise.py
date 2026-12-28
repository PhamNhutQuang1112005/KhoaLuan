import pandas as pd

from transforms.stage4_char_noise import (
    CLEANED_CONTENT_COL,
    EMOJIS_COL,
    changed_rows,
    handle_inline_emoji,
    normalize_repeated_characters,
    remove_meaningless_special_chars,
)

C = "Nội dung tự do"


def _df(*texts):
    return pd.DataFrame({C: list(texts)})


def test_inline_emoji_moves_to_column():
    out = handle_inline_emoji(_df("đẹp \U0001F60D quá \U0001F44D", "tốt"))
    assert out[C].str.split().str.join(" ").tolist() == ["đẹp rất_thích quá ưng_ý", "tốt"]
    assert out[EMOJIS_COL].iloc[0] == "\U0001F60D\U0001F44D" and pd.isna(out[EMOJIS_COL].iloc[1])
    assert out["emoji_sentiment"].iloc[0] == "pos" and pd.isna(out["emoji_sentiment"].iloc[1])
    # '_' từ emoji phải sống qua bước 15, '_' lẻ thì bị bỏ
    assert remove_meaningless_special_chars(out)[C].iloc[0].split()[1] == "rất_thích"
    assert remove_meaningless_special_chars(_df("a _ b"))[C].iloc[0].split() == ["a", "b"]


def test_special_chars():
    out = remove_meaningless_special_chars(_df("hàng~đẹp^^ giá 1.000₫!", "~~~"))
    assert out[C].iloc[0].split() == ["hàng", "đẹp", "giá", "1.000₫!"]
    assert pd.isna(out[C].iloc[1])


def test_repeated():
    out = normalize_repeated_characters(_df("đẹppppp quááá!!!!! 1000000", "gooood xoong ....."))
    assert out[C].tolist() == ["đẹp quá! 1000000", "good xoong ..."]


def test_changed_rows():
    b = _df("đẹppp", "tốt")
    s = changed_rows(b, normalize_repeated_characters(b))
    assert len(s) == 1 and s[CLEANED_CONTENT_COL].iloc[0] == "đẹp"


def test_ascii_emoticons_and_typographic_punctuation():
    from transforms.stage4_char_noise import handle_inline_emoji, remove_meaningless_special_chars

    df = pd.DataFrame({"Nội dung tự do": ["đẹp <3 ok:)) lúc 10:30", "hơi tệ :(", "it’s 6–7 ngày"]})
    out = remove_meaningless_special_chars(handle_inline_emoji(df))
    assert out["Nội dung tự do"].str.split().tolist() == [
        ["đẹp", "yêu_thích", "ok", "vui_vẻ", "lúc", "10:30"], ["hơi", "tệ", "buồn"], ["it's", "6-7", "ngày"]]
    assert out["emoji_sentiment"].tolist()[:2] == ["pos", "neg"]


def _with_criteria():
    return pd.DataFrame({
        C: ["đẹp \U0001F60D", "tốt"],
        "Tiêu chí đánh giá": ["Pin: trâuuu\nMàu: ~", None],
        "Pin": ["trâuuu \U0001F44D", "~~đẹp"],
        "Màu": ["~", "xanh"],
    })


def test_criteria_cleaned_in_new_columns_and_originals_kept():
    from transforms.stage4_char_noise import CRITERIA_CLEANED_SUFFIX as S, criteria_columns

    df = _with_criteria()
    out = normalize_repeated_characters(remove_meaningless_special_chars(handle_inline_emoji(df)))
    assert list(out.columns) == [C, "emojis", "emoji_sentiment", "Tiêu chí đánh giá", "Pin", "Pin" + S, "Màu", "Màu" + S]
    assert out["Pin"].tolist() == df["Pin"].tolist() and out["Màu"].tolist() == df["Màu"].tolist()  # cột gốc giữ nguyên
    assert out["Pin" + S].str.split().str.join(" ").tolist() == ["trâu ưng_ý", "đẹp"]
    assert out["Màu" + S].isna().iloc[0] and out["Màu" + S].iloc[1] == "xanh"  # chỉ ký tự đặc biệt -> NA
    assert criteria_columns(out) == ["Pin", "Màu"]  # cột '(đã làm sạch)' không bị coi là tiêu chí


def test_criteria_emoji_merged_into_row_emoji_columns():
    out = handle_inline_emoji(_with_criteria())
    assert out[EMOJIS_COL].iloc[0] == "\U0001F60D \U0001F44D" and pd.isna(out[EMOJIS_COL].iloc[1])
    assert out["emoji_sentiment"].iloc[0] == "pos"
    only_criteria = handle_inline_emoji(pd.DataFrame({C: ["tốt"], "Pin": ["\U0001F44D"]}))
    assert only_criteria[EMOJIS_COL].iloc[0] == "\U0001F44D" and only_criteria["emoji_sentiment"].iloc[0] == "pos"


def test_criteria_steps_chain_from_cleaned_column():
    from transforms.stage4_char_noise import CRITERIA_CLEANED_SUFFIX as S

    step1 = handle_inline_emoji(_with_criteria())
    step2 = remove_meaningless_special_chars(step1)
    assert step2["Pin" + S].iloc[1].strip() == "đẹp"  # '~~' bỏ khỏi bản đã làm sạch (khoảng trắng dọn ở bước 16)
    again = normalize_repeated_characters(step2)
    assert again["Pin" + S].iloc[0].split()[0] == "trâu"  # bước sau đọc bản đã làm sạch, không quay về cột gốc


def test_changed_rows_includes_criteria_changes():
    from transforms.stage4_char_noise import CRITERIA_CLEANED_SUFFIX as S

    b = pd.DataFrame({C: ["tốt", "ổn"], "Pin": ["trâuuu", "ổn"], "Màu": ["xanh", "đỏ"]})
    s = changed_rows(b, normalize_repeated_characters(b))
    assert s.index.tolist() == [0] and s["Pin" + S].iloc[0] == "trâu" and "Màu" + S not in s.columns
