
class ShoppingCart:
    def __init__(self):
        self.items = []

    def __add__(self, item):
        new_cart = ShoppingCart()
        new_cart.items = self.items.copy()
        new_cart.items.append(item)
        return new_cart

    def __len__(self):
        return len(self.items)
    
    
    def __iter__(self):
        return iter(self.items)


if __name__ == "__main__":
    original_cart = ShoppingCart()
    cart = original_cart + ("Ноутбук", 75000)

    print("Длина исходной корзины:", len(original_cart))
    print("После первого добавления:", len(cart))

    cart = cart + ("Мышь", 1200)
    cart = cart + ("Клавиатура", 3500)

    print("После трёх добавлений:", len(cart))
    for item in cart:
        print(item)