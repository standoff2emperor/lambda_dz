def clean_names(text):
    cleaned = text.strip()
    if cleaned == "":
        return ""
    words = cleaned.split()
    formatted = list(map(lambda x: x.title(), words))
    return ", ".join(formatted)
def main():
    test_1 = "  яРИК   аРтЕм   ЛеРа  "
    test_2 = "  ГлЕб  "
    test_3 = "     "
    print('"' + clean_names(test_1) + '"')
    print('"' + clean_names(test_2) + '"')
    print('"' + clean_names(test_3) + '"')
if __name__ == "__main__":
    main()
