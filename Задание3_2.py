# а) Сумма кубов от 20 до 40
a_sum_cubes = sum(i**3 for i in range(20, 41))

# б) Сумма квадратов от a до 50
a = int(input("Введите a (0 ≤ a ≤ 50): "))
while not (0 <= a <= 50):
    a = int(input("Неверно! Введите a (0 ≤ a ≤ 50): "))
b_sum_squares = sum(i**2 for i in range(a, 51))

# в) Сумма квадратов от 1 до n
n = int(input("Введите n (1 ≤ n ≤ 100): "))
while not (1 <= n <= 100):
    n = int(input("Неверно! Введите n (1 ≤ n ≤ 100): "))
c_sum_squares = sum(i**2 for i in range(1, n+1))

# г) Сумма квадратов от a до b
a_val = int(input("Введите a: "))
b_val = int(input("Введите b (b ≥ a): "))
while b_val < a_val:
    b_val = int(input("b должно быть ≥ a. Введите b: "))
d_sum_squares = sum(i**2 for i in range(a_val, b_val+1))

print(f"а) {a_sum_cubes}")
print(f"б) {b_sum_squares}")
print(f"в) {c_sum_squares}")
print(f"г) {d_sum_squares}")