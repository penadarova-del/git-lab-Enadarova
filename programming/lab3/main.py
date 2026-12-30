# Лабораторная работа №3

def main():
    numbers = [5, 10, 15, 20]

    total = sum(numbers)
    average = total / len(numbers)

    print("Список чисел:", numbers)
    print("Сумма чисел:", total)
    print("Среднее значение:", average)


if __name__ == "__main__":
    main()