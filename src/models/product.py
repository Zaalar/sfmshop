from src.models.exceptions import (
    NegativePriceError,
    InsufficientStockError,
    ValidationError,
)
from src.models.mixins import LoggableMixin, ValidatableMixin, SerializableMixin
from dataclasses import dataclass


@dataclass
class Product(LoggableMixin, ValidatableMixin, SerializableMixin):
    name: str
    price: float
    quantity: int = 0

    def __post_init__(self):
        self.validate()
        self.log(f"Создан товар: {self.name}, цена: {self.price}")

    def get_total_price(self):
        return self.price * self.quantity

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.price < other.price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price

    def __str__(self):
        return (
            f"Товар: {self.name}, Цена: {self.price} руб., Количество: {self.quantity}"
        )

    def reduce_stock(self, requested_quantity):
        if requested_quantity < 0:
            raise ValidationError("Запрошенное количество не может быть отрицательным")
        if requested_quantity > self.quantity:
            raise InsufficientStockError(
                f"Товара недостаточно. На складе: {self.quantity}, требуется: {requested_quantity}"
            )
        self.quantity -= requested_quantity

    def __repr__(self):
        return f"Product('{self.name}', {self.price}, {self.quantity})"

    def set_pric(self, price):
        if price < 0:
            raise ValidationError("Цена не может быть отрицательной")
        else:
            self.price = price
    def validate(self):
        if self.price < 0:
            raise ValueError("Цена не может быть отрицательной")
        if self.quantity < 0:
            raise ValueError("Количество не может быть отрицательным")
        return True
    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data["name"],
            price=data["price"],
            quantity=data["quantity"]
            )

    @staticmethod
    def calculate_discount(price, discount_percent):
        return price * (1 - discount_percent / 100)
