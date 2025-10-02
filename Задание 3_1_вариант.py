def analyze_number(n):
    digits = [int(d) for d in str(n)]
    last_digit = digits[-1]

    return {
        'count_4': digits.count(4),
        'count_last_digit': digits.count(last_digit),
        'even_count': sum(1 for d in digits if d % 2 == 0),
        'sum_gt_5': sum(d for d in digits if d > 5),
        'count_0_and_5': digits.count(0) + digits.count(5),
        'product_gt_7': prod(d for d in digits if d > 7) or 0
    }


# Вспомогательная функция для произведения
from math import prod