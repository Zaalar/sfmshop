# Файл scripts/lesson_33_cart.py
class Cart:
    def __init__(self):
        self.items = []  # список кортежей (название, цена)

    # Реализуй __add__, __len__, __getitem__, __call__

    def __add__(self, item):
        new_cart = Cart()
        new_cart.items = self.items.copy()
        new_cart.items.append(item)
        return new_cart

    def __len__(self):
        return len(self.items)

    def __getitem__(self, key):
        return self.items[key]

    def __call__(self):
        return sum(item[1] for item in self.items)

cart = Cart()
cart = cart + ("Ноутбук", 75000)
cart = cart + ("Мышь", 1200)
cart = cart + ("Клавиатура", 3500)

print(len(cart))
print(cart[0][0])
for name, price in cart:
    print(f"{name}: {price}")
print(cart())