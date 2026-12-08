from abc import ABC, abstractmethod

from src.models.exceptions import (
    NegativePriceError,
    InsufficientStockError,
    ValidationError,
)
from src.models.mixins import LoggableMixin, ValidatableMixin, SerializableMixin
from src.models.metaclasses import ModelMeta
from dataclasses import dataclass

class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, price: float) -> float:
        pass

class PercentDiscount(DiscountStrategy):
    def __init__(self, percent: float):
        self.percent = percent

    def apply(self, price: float) -> float:
        return price * (1 - self.percent / 100)

class FixedDiscount(DiscountStrategy):
    def __init__(self, amount: float):
        self.amount = amount

    def apply(self, price: float) -> float:
        return max(0, price - self.amount)

@dataclass
class Product(LoggableMixin, ValidatableMixin, SerializableMixin, metaclass=ModelMeta):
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

    def set_price(self, price):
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

    def calculate_price(self, discount: DiscountStrategy | None = None) -> float:
        if discount is None:
            return self.price
        return discount.apply(self.price)

