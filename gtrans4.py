import asyncio
from mytrans import NAME, AUTHOR
from mytrans.gtrans4_async import LangDetect, TransLate, CodeLang, LanguageList

async def main():
    print(NAME)
    print(AUTHOR)

    txt = "Доброго дня. Як справи?"
    print(txt)
    print(await LangDetect(txt, "all"))
    print(await TransLate(txt, "auto", "en"))
    print(await CodeLang("En"))
    print(await CodeLang("English"))
    await LanguageList("screen", "Добрий день")  # довго, але можна

if __name__ == "__main__":
    asyncio.run(main())