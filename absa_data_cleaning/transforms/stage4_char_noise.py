"""
transforms/stage4_char_noise.py
=================================
GIAI ĐOẠN 4 — LÀM SẠCH NHIỄU KÝ TỰ TRONG CÂU. Thứ tự:

  12. Bước 14 `handle_inline_emoji`              — emoji xen giữa câu.
  13. Bước 15 `remove_meaningless_special_chars` — ký tự đặc biệt vô nghĩa.
  14. Bước 13 `normalize_repeated_characters`    — lặp ký tự ('đẹppppp', '!!!!!').
      Sau 14 & 15 (emoji, ký tự đặc biệt cũng hay lặp), TRƯỚC teencode
      ('khôngggg' phải rút gọn mới khớp từ điển).
  15. Bước 16 — khoảng trắng lượt 2: gọi lại
      `stage2_normalize.strip_extra_whitespace`. Đầu vào của stage 4 là đầu ra
      của stage 3.
  (+) Bước 17 — làm mới `text_norm` (content đã đổi sau các bước trên).

Bước 14/15/13 áp lên `content_col` (ghi đè) VÀ các cột tiêu chí do T1.6 tách ra
(`criteria_columns`): kết quả của tiêu chí nằm ở cột mới '<tiêu chí> (đã làm sạch)'
sau cột gốc (cột gốc giữ nguyên). Ô tiêu chí chỉ có emoji -> nghĩa của emoji; chỉ có
ký tự đặc biệt -> NA. Emoji trong tiêu chí được gộp vào `emojis`/`emoji_sentiment` của dòng.

Mỗi bước 14/15/13 có file suspect đi kèm: `changed_rows(before, after)` liệt kê
dòng bị đổi (nội dung gốc + `CLEANED_CONTENT_COL`, và cột '(đã làm sạch)' của tiêu chí có đổi)
để người kiểm duyệt đối chiếu; dữ liệu vẫn đi tiếp bản đã làm sạch, sửa nhầm thì merge lại theo review_id.

Checkpoint sau giai đoạn: v4_char_cleaned.
"""

import re
import unicodedata

import pandas as pd

from dataio.dictionary_loader import load_emoji_dict
from transforms.stage1_structure import CONTENT_COL, CRITERIA_COL
from transforms.stage2_normalize import _map_text, text_columns
from transforms.utils_text import _EMOJI_CHAR_RE

EMOJIS_COL = "emojis"
EMOJI_SENTIMENT_COL = "emoji_sentiment"
CLEANED_CONTENT_COL = "Nội dung đã làm sạch"
# Cột tiêu chí (T1.6) KHÔNG bị ghi đè: kết quả bước 14/15/13 nằm ở cột mới = tên cột + hậu tố này,
# ngay sau cột gốc; các bước sau (và giai đoạn 6) đọc cột này thay cho cột gốc.
CRITERIA_CLEANED_SUFFIX = " (đã làm sạch)"


def criteria_columns(df: pd.DataFrame, content_col: str = CONTENT_COL) -> list[str]:
    """Các cột tiêu chí GỐC do T1.6 tách từ 'Tiêu chí đánh giá' (cột văn bản, trừ nội dung, cột
    'Tiêu chí đánh giá' nguyên bản, emoji và các cột kết quả '(đã làm sạch)')."""
    skip = {content_col, CRITERIA_COL, EMOJIS_COL, EMOJI_SENTIMENT_COL}
    return [c for c in text_columns(df, content_col) if c not in skip and not c.endswith(CRITERIA_CLEANED_SUFFIX)]


def criteria_source_col(df: pd.DataFrame, col: str) -> str:
    """Cột nên đọc cho tiêu chí `col`: bản '(đã làm sạch)' nếu đã có, ngược lại chính `col`."""
    cleaned = col + CRITERIA_CLEANED_SUFFIX
    return cleaned if cleaned in df.columns else col


def _text_sources(df: pd.DataFrame, content_col: str) -> list[pd.Series]:
    """Nội dung + giá trị hiện tại của mọi cột tiêu chí (bản đã làm sạch nếu có)."""
    return [df[content_col]] + [df[criteria_source_col(df, c)] for c in criteria_columns(df, content_col)]


def _map_criteria(df: pd.DataFrame, fn, content_col: str = CONTENT_COL) -> pd.DataFrame:
    """Áp `fn(str) -> str` lên từng cột tiêu chí, ghi vào cột '(đã làm sạch)' (tạo ngay sau cột gốc
    nếu chưa có; có rồi thì làm tiếp từ bản đó). Ô NA giữ nguyên, kết quả rỗng thành NA."""
    out = df.copy()
    for col in criteria_columns(df, content_col):
        src, cleaned = criteria_source_col(out, col), col + CRITERIA_CLEANED_SUFFIX
        values = _map_text(out[[src]], fn, [src])[src]
        if cleaned in out.columns:
            out[cleaned] = values
        else:
            out.insert(out.columns.get_loc(col) + 1, cleaned, values)
    return out

# Từ có chữ lặp hợp lệ — không được rút gọn ở `normalize_repeated_characters`.
REPEATED_CHAR_WHITELIST = {"good", "free", "xoong"}

# Dấu câu còn mang nghĩa; mọi ký tự khác không phải chữ/số/khoảng trắng/dấu
# kết hợp/ký hiệu tiền tệ bị coi là rác ở `remove_meaningless_special_chars`.
_MEANINGFUL_PUNCT = set(".,!?:;'\"()-/%+&@#$=*…")

_EMOJI_RUN_RE = re.compile(_EMOJI_CHAR_RE.pattern + "+")
# Emoticon ASCII (':))', '<3', '^^', ':v', 'T_T') cũng mang cảm xúc như emoji -> nghĩa + sentiment.
# Không khớp khi dính số phía trước ("10:30", "1:3").
_EMOTICON_RE = re.compile(r"(?<![\d:/<^=])(?:<3+|\^[_-]?\^+|T_T|[:=;]['-]?(?:\)+|D+|>+|P+|p+|3+|v+|\(+|<+))(?![\w)])")


def _emoticon_meaning(e: str) -> tuple[str, str]:
    if e.startswith("<3"):
        return "yêu_thích", "pos"
    if e == "T_T" or e[-1] in "(<":
        return "buồn", "neg"
    return "vui_vẻ", "pos"
_LETTER_RUN_RE = re.compile(r"([^\W\d_])\1{2,}", re.IGNORECASE)
_PUNCT_RUN_RE = re.compile(r"([!?,:;\-*=+/])\1+")
_DOT_RUN_RE = re.compile(r"\.{3,}")
_WORD_RE = re.compile(r"\w+")


# Ký tự bổ nghĩa đi kèm emoji (VS16, ZWJ, keycap, màu da, giới tính) — bỏ qua khi tra từ điển.
_EMOJI_MODIFIERS = set("\ufe0f\u200d\u20e3\u2640\u2642") | {chr(c) for c in range(0x1F3FB, 0x1F400)}


def _emoji_units(run: str) -> list:
    """Tách 1 chuỗi emoji liền nhau thành các đơn vị (cờ = 2 ký tự ghép lại)."""
    chars = [c for c in run if c not in _EMOJI_MODIFIERS]
    units, i = [], 0
    while i < len(chars):
        if 0x1F1E6 <= ord(chars[i]) <= 0x1F1FF and i + 1 < len(chars):
            units.append(chars[i] + chars[i + 1])
            i += 2
        else:
            units.append(chars[i])
            i += 1
    return units


def _run_to_words(run: str, emo: dict) -> str:
    """Emoji -> nghĩa nối '_' (vd 'rất_thích'); emoji liền nhau cùng nghĩa chỉ giữ 1; chưa biết -> bỏ."""
    words = []
    for u in _emoji_units(run):
        if u in emo and (not words or words[-1] != emo[u][0]):
            words.append(emo[u][0])
    return f" {' '.join(words)} " if words else " "


def _row_sentiment(runs: list, emo: dict, emoticons: list = ()):
    sents = [emo[u][1] for r in runs for u in _emoji_units(r) if u in emo] + [_emoticon_meaning(e)[1] for e in emoticons]
    if not sents:
        return pd.NA
    score = sents.count("pos") - sents.count("neg")
    return "pos" if score > 0 else "neg" if score < 0 else "neu"


def handle_inline_emoji(df: pd.DataFrame, content_col: str = CONTENT_COL) -> pd.DataFrame:
    """Bước 14 — Emoji giữ tín hiệu cảm xúc, KHÔNG xoá hẳn:
      - thay tại chỗ trong `content_col` bằng nghĩa tiếng Việt nối '_' theo
        `dictionary/emoji_meaning.txt` ('đẹp 😍' -> 'đẹp  rất_thích', dọn khoảng
        trắng ở bước 16 lượt 2); emoji chưa có trong từ điển chỉ bị bỏ khỏi câu;
      - emoticon ASCII (':))', '<3', '^^', ':v', ':(') xử lý giống emoji (`_EMOTICON_RE`);
      - `EMOJIS_COL`: emoticon rồi emoji gốc theo thứ tự xuất hiện (NA nếu không có);
      - `EMOJI_SENTIMENT_COL`: pos/neg/neu theo đa số emoji đã biết (NA nếu không có).
    Các cột tiêu chí cũng được xử lý giống `content_col` (kết quả ở cột '(đã làm sạch)',
    xem `_map_criteria`); emoji của chúng được GỘP vào `EMOJIS_COL`/`EMOJI_SENTIMENT_COL`
    của dòng (nội dung trước, rồi các tiêu chí theo thứ tự cột).
    """
    emo = load_emoji_dict()

    def _sub(s: str) -> str:
        s = _EMOTICON_RE.sub(lambda m: f" {_emoticon_meaning(m.group())[0]} ", s)
        return _EMOJI_RUN_RE.sub(lambda m: _run_to_words(m.group(), emo), s)

    sources = _text_sources(df, content_col)  # đọc TRƯỚC khi đổi emoji thành chữ
    out = _map_criteria(_map_text(df, _sub, [content_col]), _sub, content_col)
    runs = [[_EMOJI_RUN_RE.findall(v) if isinstance(v, str) else [] for v in s] for s in sources]
    emoticons = [[_EMOTICON_RE.findall(v) if isinstance(v, str) else [] for v in s] for s in sources]
    emoji_text, sentiment = [], []
    for i in range(len(df)):
        parts = [" ".join(e[i] + ["".join(r[i])]).strip() for r, e in zip(runs, emoticons)]
        emoji_text.append(" ".join(p for p in parts if p) or pd.NA)
        sentiment.append(_row_sentiment([x for r in runs for x in r[i]], emo, [x for e in emoticons for x in e[i]]))
    new_cols = {
        EMOJIS_COL: pd.Series(emoji_text, index=df.index),
        EMOJI_SENTIMENT_COL: pd.Series(sentiment, index=df.index),
    }
    pos = out.columns.get_loc(content_col) + 1
    for name, values in new_cols.items():
        if name in out.columns:
            out[name] = values
        else:
            out.insert(pos, name, values)
            pos += 1
    return out


def unknown_emojis(df: pd.DataFrame, content_col: str = CONTENT_COL) -> pd.Series:
    """Đếm emoji trong `content_col` và các cột tiêu chí CHƯA có trong từ điển (index = emoji), để bổ sung."""
    emo = load_emoji_dict()
    units = [
        u for s in _text_sources(df, content_col) for v in s.dropna().astype(str)
        for r in _EMOJI_RUN_RE.findall(v) for u in _emoji_units(r) if u not in emo
    ]
    return pd.Series(units, dtype="object").value_counts()


_GLUE = "\x00"  # '_' nối 2 chữ (vd 'rất_thích' từ emoji) được giữ qua bước lọc
_GLUED_UNDERSCORE_RE = re.compile(r"(?<=[^\W_])_(?=[^\W_])")


def _keep_char(c: str) -> bool:
    return (
        c == _GLUE or c.isalnum() or c.isspace() or c in _MEANINGFUL_PUNCT
        or unicodedata.category(c) in ("Sc", "Mn", "Mc", "Me")
    )


# Biến thể typographic -> dạng ASCII có nghĩa thay vì bị xoá ('it’s' -> "it's", '6–7' -> '6-7').
_PUNCT_VARIANTS = str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "→": "->"})


def _drop_special(s: str) -> str:
    s = _GLUED_UNDERSCORE_RE.sub(_GLUE, s.translate(_PUNCT_VARIANTS))
    return "".join(c if _keep_char(c) else " " for c in s).replace(_GLUE, "_")


def remove_meaningless_special_chars(df: pd.DataFrame, content_col: str = CONTENT_COL) -> pd.DataFrame:
    """Bước 15 — Thay ký tự đặc biệt vô nghĩa ('~', '^', '|', '[]', '•'...)
    bằng khoảng trắng; giữ chữ, số, dấu câu có nghĩa (`_MEANINGFUL_PUNCT`) và
    ký hiệu tiền tệ. Ô chỉ còn rác -> NA. Áp cả lên các cột tiêu chí (cột '(đã làm sạch)')."""
    return _map_criteria(_map_text(df, _drop_special, [content_col]), _drop_special, content_col)


def _collapse_word(m: re.Match, whitelist: set) -> str:
    w = m.group()
    if w.lower() in whitelist:
        return w
    two = _LETTER_RUN_RE.sub(lambda r: r.group(1) * 2, w)  # 'gooood' -> 'good'
    return two if two.lower() in whitelist else _LETTER_RUN_RE.sub(r"\1", w)


def normalize_repeated_characters(
    df: pd.DataFrame,
    content_col: str = CONTENT_COL,
    whitelist: set = REPEATED_CHAR_WHITELIST,
) -> pd.DataFrame:
    """Bước 13 — Rút gọn ký tự lặp kéo dài: chữ lặp >= 3 lần -> 1 ('đẹppppp' ->
    'đẹp'; chữ số không đụng, '1000000' giữ nguyên), bỏ qua từ trong
    `whitelist`; '!!!!!' -> '!', '....' -> '...'. Chữ lặp đúng 2 lần
    ('đẹpp') là mơ hồ nên giữ nguyên. Áp cả lên các cột tiêu chí (cột '(đã làm sạch)')."""

    def fn(s: str) -> str:
        s = _WORD_RE.sub(lambda m: _collapse_word(m, whitelist), s)
        return _DOT_RUN_RE.sub("...", _PUNCT_RUN_RE.sub(r"\1", s))

    return _map_criteria(_map_text(df, fn, [content_col]), fn, content_col)


def _differs(before: pd.Series, after: pd.Series) -> pd.Series:
    return before.astype(object).fillna("") != after.reindex(before.index).astype(object).fillna("")


def changed_rows(before: pd.DataFrame, after: pd.DataFrame, content_col: str = CONTENT_COL) -> pd.DataFrame:
    """File suspect cho bước 14/15/13: các dòng mà `content_col` HOẶC một cột tiêu chí bị đổi, lấy
    từ `before` (nội dung gốc) + cột `CLEANED_CONTENT_COL` (bản sau xử lý) ngay sau `content_col`,
    và cột '(đã làm sạch)' (bản sau xử lý) ngay sau mỗi cột tiêu chí có dòng bị đổi. Giữ index gốc."""
    a = after[content_col].reindex(before.index)
    changed = _differs(before[content_col], a)
    criteria_changed = {}
    for col in criteria_columns(after, content_col):
        cleaned = col + CRITERIA_CLEANED_SUFFIX
        if cleaned in after.columns:
            diff = _differs(before[criteria_source_col(before, col)], after[cleaned])
            if diff.any():
                criteria_changed[col] = after[cleaned].reindex(before.index)
                changed |= diff
    out = before.loc[changed].copy()
    out.insert(out.columns.get_loc(content_col) + 1, CLEANED_CONTENT_COL, a[changed])
    for col, values in criteria_changed.items():
        cleaned = col + CRITERIA_CLEANED_SUFFIX
        if cleaned in out.columns:
            out[cleaned] = values[changed]
        else:
            out.insert(out.columns.get_loc(col) + 1, cleaned, values[changed])
    return out
