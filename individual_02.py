if __name__ == "__main__":
    raw_input = input("Введите список вещественных чисел через пробел: ").split()
    if not raw_input:
        print("Ошибка: список не может быть пустым")
        raise SystemExit(1)
        
    original = [float(x) for x in raw_input]

    min_abs_index = 0
    for i in range(1, len(original)):
        if abs(original[i]) < abs(original[min_abs_index]):
            min_abs_index = i
    print(f"Индекс первого элемента с минимальным модулем: {min_abs_index} (значение: {original[min_abs_index]})")

    first_neg_index = -1
    for i in range(len(original)):
        if original[i] < 0:
            first_neg_index = i
            break
            
    if first_neg_index == -1:
        print("Недостаточно граничных элементов (нет отрицательных чисел)")
    else:
        sum_after_neg = sum(abs(x) for x in original[first_neg_index + 1:])
        print(f"Сумма модулей после первого отрицательного (индекс {first_neg_index}): {sum_after_neg}")

    try:
        a = float(input("Введите a: "))
        b = float(input("Введите b: "))
        if a > b:
            print("Ошибка: должно быть a <= b")
            raise SystemExit(1)
    except ValueError:
        print("Ошибка: введены некорректные числа")
        raise SystemExit(1)

    transformed = []
    for item in original:
        if not (a <= item <= b):
            transformed.append(item)
            
    print(f"Исходный список: {original}")
    print(f"Список после удаления элементов из [{a}, {b}]: {transformed}")