def parse_item(line):
    clean = lambda text: text.strip()

    left, sep1, rest = line.partition("|")
    if sep1 == "":
        return None

    middle, sep2, right = rest.partition("|")
    if sep2 == "":
        return None

    code = clean(left).upper()
    name = clean(middle)
    count_str = clean(right)

    if code == "" or name == "" or count_str == "":
        return None

    if not count_str.isdigit():
        return None

    count = int(count_str)
    if count <= 0:
        return None

    return (code, name, count)


def main():
    tests = [
        " bk-12 | Тетрадь | 4 ",
        " pen-1|Ручка|0",
        "a-3|Ластик|два",
        "x-2|Папка"
    ]

    for line in tests:
        res = parse_item(line)
        print(line, "->", res)


if __name__ == "__main__":
    main()
