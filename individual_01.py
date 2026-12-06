if __name__ == "__main__":
    raw_input = input("Введите ровно 10 целых чисел через пробел: ")
    
    values = []
    for part in raw_input.split():
        values.append(int(part))
        
    values_comp = [int(part) for part in raw_input.split()]
    print(f"Проверка совпадения списков: {values == values_comp}")

    if len(values) != 10:
        print("Ошибка: требуется ровно 10 элементов")
        raise SystemExit(1)

    product = 1
    count = 0
    
    for item in values:
        if item > 0 and item % 3 == 0:
            product *= item
            count += 1

    print(f"Исходный список: {values}")
    
    if count == 0:
        print("Нет положительных элементов, кратных 3.")
        print(f"Их количество: 0, произведение: 1 (пустая выборка)")
    else:
        print(f"Количество положительных элементов, кратных 3: {count}")
        print(f"Их произведение: {product}")