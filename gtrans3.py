from mytrans.gtrans3_sync import LangDetect, TransLate, CodeLang, LanguageList

def main():
    txt = "Доброго дня. Як справи?"
    print(txt)
    print(LangDetect(txt, "all"))
    print(TransLate(txt, "auto", "en"))
    print(CodeLang("En"))
    print(CodeLang("English"))
    LanguageList("screen", "Добрий день")  # за бажанням

if __name__ == "__main__":
    main()