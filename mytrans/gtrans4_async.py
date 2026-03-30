import sys
from googletrans import LANGUAGES, Translator

def _normalize_lang(lang: str) -> tuple[bool, str]:
    if not lang or not str(lang).strip():
        return False, "Помилка: параметр lang порожній."
    return True, str(lang).strip()

async def CodeLang(lang: str) -> str:
    ok, lang = _normalize_lang(lang)
    if not ok:
        return lang

    code = lang.lower()
    if code in LANGUAGES:
        return LANGUAGES[code].capitalize()

    name = lang.lower()
    for c, n in LANGUAGES.items():
        if n == name:
            return c

    return f"Помилка: мову '{lang}' не знайдено."

async def LangDetect(text: str, set: str = "all") -> str:
    if sys.version_info < (3, 13):
        return "Помилка: модуль gtrans4_async призначений для Python 3.13+."

    if not text or not text.strip():
        return "Помилка: text порожній."

    try:
        tr = Translator()
        d = await tr.detect(text[:2000])
        if set == "lang":
            return d.lang
        if set == "confidence":
            return str(d.confidence)
        return f"Detected(lang={d.lang}, confidence={d.confidence})"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

async def TransLate(text: str, scr: str, dest: str) -> str:
    if sys.version_info < (3, 13):
        return "Помилка: модуль gtrans4_async призначений для Python 3.13+."

    if not text or not text.strip():
        return "Помилка: text порожній."
    if not dest or not str(dest).strip():
        return "Помилка: dest порожній."

    dest_code = str(dest).strip().lower()
    if dest_code not in LANGUAGES:
        conv = await CodeLang(dest)
        if conv.startswith("Помилка"):
            return conv
        dest_code = conv

    try:
        tr = Translator()
        res = await tr.translate(text, dest=dest_code)
        return res.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

async def LanguageList(out: str = "screen", text: str | None = None) -> str:
    if sys.version_info < (3, 13):
        return "Помилка: модуль gtrans4_async призначений для Python 3.13+."

    out = (out or "screen").strip().lower()
    tr = Translator()

    headers = ["Code", "Language"]
    has_text = text is not None and str(text).strip() != ""
    if has_text:
        headers.append("Translation")

    rows = []
    for code, name in sorted(LANGUAGES.items()):
        row = [code, name.capitalize()]
        if has_text:
            try:
                t = await tr.translate(str(text), dest=code)
                row.append(t.text)
            except Exception:
                row.append("[error]")
        rows.append(row)

    col_w = [max(len(headers[i]), max(len(r[i]) for r in rows)) for i in range(len(headers))]
    def fmt(r): return " | ".join(r[i].ljust(col_w[i]) for i in range(len(headers)))

    table = fmt(headers) + "\n" + "-+-".join("-"*w for w in col_w) + "\n" + "\n".join(fmt(r) for r in rows)

    if out == "file":
        Path("languages_gtrans4.txt").write_text(table, encoding="utf-8")
        return "Ok"
    print(table)
    return "Ok"