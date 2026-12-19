def make_rating(students):
    res = sorted(students, key=lambda item: (-item[1], item[0].lower()))
    return res
def main():
    data = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    rating = make_rating(data)
    print("Рейтинг:", rating)
    print("Исходный список:", data)
    empty_list = []
    print("Пустой список:", make_rating(empty_list))
if __name__ == "__main__":
    main()
