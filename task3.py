def select_orders(codes):
    temp = [c.strip().upper() for c in codes]
    result = list(filter(lambda x: len(x) == 8 and x[:4] == "ORD-" and x[4:].isdigit(), temp))
    return result
def main():
    test_1 = [" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]
    test_2 = []
    print("Тест 1:", select_orders(test_1))
    print("Исходный список 1:", test_1)
    print("Тест 2:", select_orders(test_2))
if __name__ == "__main__":
    main()
