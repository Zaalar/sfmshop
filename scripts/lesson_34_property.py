class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price  # присваивание пройдёт через сеттер

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Цена не может быть отрицательной")
        self._price = value



product = Product("Ноутбук", 1000)
print(product.price)                      # → 1000

try:
    product.price = -1000                # отрицательная цена — сеттер должен бросить ValueError
    print("ОШИБКА: сеттер не сработал")   # сюда попадём, только если валидация сломана
except ValueError:
    print("Перехвачено, цена не изменилась")

product.price = 1500                     # корректная новая цена
print(product.price)                      # → новая цена