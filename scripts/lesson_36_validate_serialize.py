import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.models.order import Order, OrderValidator
from src.models.product import Product

class SimpleUser:
    def __init__(self, name: str):
        self.name = name


def main() -> None:
    product = Product(name="Ноутбук", price=1000, quantity=10)
    print(product.is_valid())
    product_json = product.to_json()
    print(product_json)
    print(type(product_json))

    try:
        Product(name="Мышь", price=-50, quantity=5)
    except ValueError as exc:
        print(f"Ошибка: {exc}")


    user = SimpleUser("Иван")
    order = Order(products=[product], order_id=1, user=user)
    print(order.is_valid())
    order_json = order.to_json()
    print(order_json)

    invalid_order = Order(products=[product], order_id=2, user=user)
    invalid_order.products = []
    try:
        OrderValidator.validate(invalid_order)
    except ValueError:
        print(False)

    print([cls.__name__ for cls in Product.__mro__])


if __name__ == "__main__":
    main()