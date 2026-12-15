from abc import ABC, abstractmethod

from src.models.exceptions import (
    NegativePriceError,
    InsufficientStockError,
    ValidationError,
)
from src.models.mixins import LoggableMixin, ValidatableMixin, SerializableMixin
from src.models.metaclasses import ModelMeta
from src.models.descriptors import PositiveNumber, CachedProperty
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

class Product(LoggableMixin, ValidatableMixin, SerializableMixin, metaclass=ModelMeta):
    price = PositiveNumber("_price")
    quantity = PositiveNumber("_quantity")
    def __init__(self, name: str, price: float, quantity: int = 0):
        self.name = name
        self.price = price
        self.quantity = quantity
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

    @CachedProperty
    def total_value(self):
        return self.price * self.quantity

