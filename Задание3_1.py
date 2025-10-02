def analyze_number(n):
    digits = [int(d) for d in str(n)]

    # 1. Количество цифр '4'
    count_4 = digits.count(4)

    # 2. Сколько раз встречается последняя цифра
    last_digit = digits[-1]
    count_last = digits.count(last_digit)

    # 3. Количество чётных цифр
    even_count = sum(1 for d in digits if d % 2 == 0)

    # 4. Сумма цифр больше 5
    sum_gt_5 = sum(d for d in digits if d > 5)

    # 5. Сколько раз встречаются 0 и 5 (всего)
    count_0_and_5 = digits.count(0) + digits.count(5)

    # 6. Произведение цифр больше 7
    product_gt_7 = 1
    has_gt_7 = False
    for d in digits:
        if d > 7:
            product_gt_7 *= d
            has_gt_7 = True
    if not has_gt_7:
        product_gt_7 = 0  # или можно вернуть 1, но логичнее 0, если нет таких цифр

    return {
        'count_4': count_4,
        'count_last_digit': count_last,
        'even_count': even_count,
        'sum_gt_5': sum_gt_5,
        'count_0_and_5': count_0_and_5,
        'product_gt_7': product_gt_7
    }


# Пример:
n = 1425489
result = analyze_number(n)
print(result)