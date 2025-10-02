class Soda:
    def __init__(self, additive=None):
        self.additive = additive

    def show_my_drink(self):
        if self.additive:
            print(f"Газировка и {self.additive}")
        else:
            print("Обычная газировка")

# Пример:
drink1 = Soda("лимон")
drink1.show_my_drink()  # Газировка и лимон

drink2 = Soda()
drink2.show_my_drink()  # Обычная газировка