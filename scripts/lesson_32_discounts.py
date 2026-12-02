from abc import ABC, abstractmethod
from src.models.product import Product

class Discount(ABC):
    @abstractmethod
    def apply(self, total: float) -> float:
        pass
    @abstractmethod
    def describe(self) -> str:
        pass

class PercentDiscount(Discount):
    def __init__(self, percent: float):
        self.percent = percent
    def apply(self, total):
        return total * (1 - self.percent / 100)
    def describe(self):
        return f"{self.percent:.0f}%"

class FixedDiscount(Discount):
    def __init__(self, amount: float):
        self.amount = amount
    def apply(self, total):
        return max(0.0, total - self.amount)
    def describe(self):
        return f"{self.amount} руб."

class Cart:
    def __init__(self, discount: Discount):
        self.discount = discount
        self.basket  = [] 
    def add(self, name: str, price: float, quantity: int = 1):
        product = Product(name, price, quantity)
        self.basket.append(product)
    def checkout(self):
        total = sum((item.price * item.quantity) for item in self.basket)
        result = self.discount.apply(total)
        print(f"Товаров в корзине: {len(self.basket)}")
        return result

if __name__ == "__main__":
    cart = Cart(PercentDiscount(10))
    cart.add("Мышь", 1500)
    cart.add("Клавиатура", 3000, 2)
    cart.add("Монитор", 18000)

    cart1 = Cart(FixedDiscount (500))
    cart1.add("Мышь", 1500)
    cart1.add("Клавиатура", 3000, 2)
    cart1.add("Монитор", 18000)

    print (cart.checkout())
    print (cart1.checkout())