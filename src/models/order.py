from datetime import datetime
import json

from src.models.exceptions import InvalidOrderError
from src.models.product import Product
from src.models.mixins import LoggableMixin, ValidatableMixin, SerializableMixin
from src.models.metaclasses import ModelMeta
from src.services.order_calculator import OrderCalculator



class Order(LoggableMixin, ValidatableMixin, SerializableMixin, metaclass=ModelMeta):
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
        user_name = self.user.name if self.user is not None else "не указан"
        self.log(f"Создан заказ для {user_name}")


    def __str__(self):
        user_name = self.user.name if self.user is not None else "не указан"
        return f"Заказ пользователя {user_name} на сумму {OrderCalculator.calculate_total(self)} руб."

    def __lt__(self, other):
        return self.order_id < other.order_id

    def __eq__(self, other):
        if not isinstance(other, Order):
            return NotImplemented
        return self.order_id == other.order_id

    def __iter__(self):
        return iter(self.products)

    def __len__(self):
        return len(self.products)

    def __contains__(self, item):
        return item in self.products

    def __add__(self, other):
        new_items = self.products + other.products
        return Order(new_items, self.order_id)

    def add_product(self, product):
        if not isinstance(product, Product):
            raise TypeError("Можно добавить только объект Product")
        self.products.append(product)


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
                    "total": OrderCalculator.calculate_total(self),
                },
            },
            ensure_ascii=False,
        )
