from mytrans.deeptr_module import LangDetect, TransLate, CodeLang, LanguageList

def main():
    txt = "Доброго дня. Як справи?"
    print(txt)
    print(LangDetect(txt, "all"))
    print(TransLate(txt, "auto", "en"))
    print(CodeLang("en"))
    print(LanguageList("screen", "Добрий день"))

if __name__ == "__main__":
    main()