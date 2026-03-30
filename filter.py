import json
import os
import re
from pathlib import Path

def split_into_sentences(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text.strip())
    if not text:
        return []
    parts = re.split(r"(?<=[.!?…])\s+", text)
    return [p.strip() for p in parts if p.strip()]

def main():
    cfg = json.loads(Path("config.json").read_text(encoding="utf-8"))
    input_file = cfg["input_file"]
    dest_lang = cfg["dest_lang"]
    module = cfg["module"]
    out = cfg.get("out", "screen")
    limit = int(cfg.get("sentences", 0))

    p = Path(input_file)
    print(f"Файл з конфігу: {input_file}")

    if not p.exists():
        print("Помилка: файл не знайдено.")
        return

    size = p.stat().st_size
    text = p.read_text(encoding="utf-8")
    sentences = split_into_sentences(text)

    print(f"Розмір файлу (bytes): {size}")
    print(f"Кількість символів: {len(text)}")
    print(f"Кількість речень (всього): {len(sentences)}")

    # визначення мови (спроба через вибраний модуль)
    text_for_work = sentences if limit <= 0 else sentences[:limit]
    chunk = " ".join(text_for_work)

    if module == "gtrans3_sync":
        from mytrans.gtrans3_sync import LangDetect, TransLate
        lang_info = LangDetect(chunk, "all")
        tr_text = TransLate(chunk, "auto", dest_lang)
    elif module == "deeptr_module":
        from mytrans.deeptr_module import LangDetect, TransLate
        lang_info = LangDetect(chunk, "all")
        tr_text = TransLate(chunk, "auto", dest_lang)
    elif module == "gtrans4_async":
        # async модуль — викликаємо через asyncio
        import asyncio
        from mytrans.gtrans4_async import LangDetect as AD, TransLate as AT
        lang_info = asyncio.run(AD(chunk, "all"))
        tr_text = asyncio.run(AT(chunk, "auto", dest_lang))
    else:
        print(f"Помилка: невідомий module '{module}'")
        return

    print(f"Мова тексту: {lang_info}")

    if out == "screen":
        print(f"\nМова перекладу: {dest_lang}")
        print(f"Модуль: {module}")
        print("\nПереклад:\n")
        print(tr_text)
        return

    if out == "file":
        # створюємо новий файл: додаємо код мови до імені
        out_name = f"{p.stem}_{dest_lang}{p.suffix}"
        Path(out_name).write_text(tr_text, encoding="utf-8")
        print("Ok")
        return

    print("Помилка: out має бути 'screen' або 'file'")

if __name__ == "__main__":
    main()