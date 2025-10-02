class Soda:
    def __init__(self, additive=None):
        self.additive = additive

    def show_my_drink(self):
        if self.additive:
            print(f"Газировка и {self.additive}")
        else:
            print("Обычная газировка")


# Пример из задания:
print("=== Примеры из задания ===")
drink1 = Soda("лимон")
drink1.show_my_drink()  # Газировка и лимон

drink2 = Soda()
drink2.show_my_drink()  # Обычная газировка

# Дополнительные тесты:
print("\n=== Дополнительные тесты ===")
drink3 = Soda("")        # Пустая строка
drink3.show_my_drink()   # Обычная газировка

drink4 = Soda("клубника")
drink4.show_my_drink()   # Газировка и клубника

drink5 = Soda(0)         # Число 0
drink5.show_my_drink()   # Обычная газировка

drink6 = Soda("вишня")
drink6.show_my_drink()   # Газировка и вишня

drink7 = Soda(None)      # Явное указание None
drink7.show_my_drink()   # Обычная газировка

print("\n=== Тест с разными типами добавок ===")
drink8 = Soda("малина")  # Обычная строка
drink8.show_my_drink()

drink9 = Soda(123)       # Число как добавка
drink9.show_my_drink()   # Газировка и 123

drink10 = Soda(False)    # Булево значение
drink10.show_my_drink()  # Обычная газировка