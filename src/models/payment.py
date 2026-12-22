from src.models.mixins import LoggableMixin, SerializableMixin
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def process(self):
        pass

class CardPayment(LoggableMixin, SerializableMixin, Payment):
    def __init__(self, amount):
        self.amount = amount
        self.log(f"Создан платеж: {amount}")

    def process(self):
        return f"Оплата картой: {self.amount} руб."

    def to_json(self):
        return {"type": "CardPayment", "amount": self.amount}


class PayPalPayment(Payment):
    def __init__(self, amount, email):
        self.amount = amount
        self.email = email

    def process(self):
        return f"Оплата PayPal ({self.email}): {self.amount} руб."


