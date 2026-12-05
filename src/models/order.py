from datetime import datetime
import json

from src.models.exceptions import InvalidOrderError
from src.models.product import Product
from src.models.mixins import LoggableMixin, ValidatableMixin, SerializableMixin



class Order(LoggableMixin, ValidatableMixin, SerializableMixin):
    def __init__(self, products, order_id=None, user=None, created_at=None):
        if not products:
            raise InvalidOrderError("Заказ невалиден: пустой список товаров")
        self.products = products
        self.order_id = order_id
        self.user = user
        if isinstance(created_at, str):
            self.created_at = datetime.strptime(created_at, "%Y-%m-%d")
        else:
            self.created_at = created_at
        self.log(f"Создан заказ: {self.order_id}")

    def __str__(self):
        user_name = self.user.name if self.user is not None else "не указан"
        return f"Заказ пользователя {user_name} на сумму {self.calculate_total()} руб."

    def __lt__(self, other):
        return self.created_at < other.created_at

    def __eq__(self, other):
        if not isinstance(other, Order):
            return NotImplemented
        return self.order_id == other.order_id

    def __iter__(self):
        return iter(self.products)

    def calculate_total(self):
        return sum(product.get_total_price() for product in self.products)

    def add_product(self, product):
        if not isinstance(product, Product):
            raise TypeError("Можно добавить только объект Product")
        self.products.append(product)

    def validate(self):
        if not self.products:
            raise ValueError("Заказ не может быть пустым")
        if self.calculate_total() < 0:
            raise ValueError("Сумма заказа не может быть отрицательной")
        return True

    def to_json(self):
        user_value = self.user.name if hasattr(self.user, "name") else self.user
        products_value = [
            p.name if hasattr(p, "name") else str(p) for p in self.products
        ]
        return json.dumps(
            {
                "class": self.__class__.__name__,
                "data": {
                    "order_id": self.order_id,
                    "user": user_value,
                    "products": products_value,
                    "total": self.calculate_total(),
                },
            },
            ensure_ascii=False,
        )