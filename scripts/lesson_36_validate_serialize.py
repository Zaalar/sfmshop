import json

from src.models.order import Order
from src.models.product import Product


class SimpleUser:
    def __init__(self, name: str):
        self.name = name


def main() -> None:
    # 1. Валидный товар и сериализация
    product = Product(name="Ноутбук", price=1000, quantity=10)
    print(product.is_valid())
    product_json = product.to_json()
    print(product_json)
    print(type(product_json))

    # 2. Невалидный товар (цена отрицательная)
    try:
        Product(name="Мышь", price=-50, quantity=5)
    except ValueError as exc:
        print(f"Ошибка: {exc}")

    # 3. Валидный заказ и сериализация
    user = SimpleUser("Иван")
    order = Order(products=[product], order_id=1, user=user)
    print(order.is_valid())
    order_json = order.to_json()
    print(order_json)

    # 4. Невалидный заказ (проверка is_valid() -> False)
    invalid_order = Order(products=[product], order_id=2, user=user)
    invalid_order.products = []
    print(invalid_order.is_valid())

    # 5. MRO класса Product
    print([cls.__name__ for cls in Product.__mro__])


if __name__ == "__main__":
    main()