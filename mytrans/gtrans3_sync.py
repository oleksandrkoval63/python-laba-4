import sys
from googletrans import LANGUAGES, Translator

def _py_guard() -> str | None:
    if sys.version_info >= (3, 13):
        return "Помилка: модуль gtrans3_sync не підтримується на Python 3.13+."
    return None

def CodeLang(lang: str) -> str:
    g = _py_guard()
    if g: return g
    if not lang or not str(lang).strip():
        return "Помилка: параметр lang порожній."

    lang = str(lang).strip()
    code = lang.lower()
    if code in LANGUAGES:
        return LANGUAGES[code].capitalize()

    name = lang.lower()
    for c, n in LANGUAGES.items():
        if n == name:
            return c

    return f"Помилка: мову '{lang}' не знайдено."

def LangDetect(text: str, set: str = "all") -> str:
    g = _py_guard()
    if g: return g
    if not text or not text.strip():
        return "Помилка: text порожній."
    try:
        tr = Translator()
        d = tr.detect(text[:2000])
        if set == "lang":
            return d.lang
        if set == "confidence":
            return str(d.confidence)
        return f"Detected(lang={d.lang}, confidence={d.confidence})"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

def TransLate(text: str, scr: str, dest: str) -> str:
    g = _py_guard()
    if g: return g
    if not text or not text.strip():
        return "Помилка: text порожній."
    if not dest or not str(dest).strip():
        return "Помилка: dest порожній."

    dest_code = str(dest).strip().lower()
    if dest_code not in LANGUAGES:
        conv = CodeLang(dest)
        if conv.startswith("Помилка"):
            return conv
        dest_code = conv

    try:
        tr = Translator()
        res = tr.translate(text, dest=dest_code)
        return res.text
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LanguageList(out: str = "screen", text: str | None = None) -> str:
    g = _py_guard()
    if g: return g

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
                row.append(tr.translate(str(text), dest=code).text)
            except Exception:
                row.append("[error]")
        rows.append(row)

    col_w = [max(len(headers[i]), max(len(r[i]) for r in rows)) for i in range(len(headers))]
    def fmt(r): return " | ".join(r[i].ljust(col_w[i]) for i in range(len(headers)))
    table = fmt(headers) + "\n" + "-+-".join("-"*w for w in col_w) + "\n" + "\n".join(fmt(r) for r in rows)

    if out == "file":
        from pathlib import Path
        Path("languages_gtrans3.txt").write_text(table, encoding="utf-8")
        return "Ok"
    print(table)
    return "Ok"