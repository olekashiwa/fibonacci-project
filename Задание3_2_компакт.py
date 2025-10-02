def get_int_input(prompt, min_val=None, max_val=None):
    while True:
        try:
            value = int(input(prompt))
            if (min_val is None or value >= min_val) and (max_val is None or value <= max_val):
                return value
            else:
                print(f"Число должно быть от {min_val} до {max_val}")
        except ValueError:
            print("Ошибка! Введите целое число.")

# Использование:
a = get_int_input("Введите a (0 ≤ a ≤ 50): ", 0, 50)
n = get_int_input("Введите n (1 ≤ n ≤ 100): ", 1, 100)