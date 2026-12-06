if __name__ == "__main__":
    raw_input = input("Введите целые числа для кортежа через пробел: ").split()
    
    if not raw_input:
        numbers = tuple()
    else:
        numbers = tuple(int(x) for x in raw_input)

    print(f"Введенный кортеж: {numbers}")

    is_sorted = True
    error_index = -1

    for i in range(1, len(numbers)):
        if numbers[i] < numbers[i - 1]:
            is_sorted = False
            error_index = i
            break 

    if is_sorted:
        print("Кортеж является неубывающим (упорядоченным).")
    else:
        print(f"Нарушение порядка! Индекс первого элемента, меньшего предыдущего: {error_index} (значение: {numbers[error_index]} < {numbers[error_index - 1]})")