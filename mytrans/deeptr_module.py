from deep_translator import GoogleTranslator
from langdetect import detect_langs

def CodeLang(lang: str) -> str:
    if not lang or not str(lang).strip():
        return "Помилка: параметр lang порожній."
    lang = str(lang).strip().lower()

    # deep_translator працює з кодами; для прикладу зробимо мінімально:
    # якщо ввели 2-5 символів — вважаємо кодом
    if 2 <= len(lang) <= 5 and lang.isalpha():
        return lang  # "назву" без таблиці тут не відновлюємо
    return f"Помилка: для deep_translator очікується ISO-код, отримано '{lang}'."

def LangDetect(text: str, set: str = "all") -> str:
    if not text or not text.strip():
        return "Помилка: text порожній."
    try:
        res = detect_langs(text)
        top = res[0]
        lang = top.lang
        conf = float(top.prob)
        if set == "lang":
            return lang
        if set == "confidence":
            return str(conf)
        return f"Detected(lang={lang}, confidence={conf})"
    except Exception as e:
        return f"Помилка визначення мови: {e}"

def TransLate(text: str, scr: str, dest: str) -> str:
    if not text or not text.strip():
        return "Помилка: text порожній."
    if not dest or not str(dest).strip():
        return "Помилка: dest порожній."
    try:
        dest_code = str(dest).strip().lower()
        return GoogleTranslator(source=scr or "auto", target=dest_code).translate(text)
    except Exception as e:
        return f"Помилка перекладу: {e}"

def LanguageList(out: str = "screen", text: str | None = None) -> str:
    # deep_translator не дає офіційно повний список мов так само зручно як LANGUAGES.
    # Для лаби можна вивести прикладовий список популярних мов.
    languages = [("en", "English"), ("de", "German"), ("uk", "Ukrainian"), ("pl", "Polish"), ("fr", "French")]

    headers = ["Code", "Language"]
    has_text = text is not None and str(text).strip() != ""
    if has_text:
        headers.append("Translation")

    rows = []
    for code, name in languages:
        row = [code, name]
        if has_text:
            t = TransLate(str(text), "auto", code)
            row.append(t)
        rows.append(row)

    col_w = [max(len(headers[i]), max(len(r[i]) for r in rows)) for i in range(len(headers))]
    def fmt(r): return " | ".join(r[i].ljust(col_w[i]) for i in range(len(headers)))
    table = fmt(headers) + "\n" + "-+-".join("-"*w for w in col_w) + "\n" + "\n".join(fmt(r) for r in rows)

    if (out or "screen").strip().lower() == "file":
        from pathlib import Path
        Path("languages_deeptr.txt").write_text(table, encoding="utf-8")
        return "Ok"
    print(table)
    return "Ok"