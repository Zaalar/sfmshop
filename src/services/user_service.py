import json
from abc import ABC, abstractmethod
from src.models.product import DiscountStrategy
from src.models.descriptors import EmailDescriptor, AgeDescriptor, PositiveNumber
from src.models.mixins import LoggableMixin, SerializableMixin
from src.models.order import Order
from src.services.order_calculator import OrderCalculator



class UserAccount(LoggableMixin, SerializableMixin):
    email = EmailDescriptor()
    age = AgeDescriptor()
    balance = PositiveNumber("_balance")
    user_id = PositiveNumber("_user_id")

    def __init__(self, user_id, name, email, age, balance):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.age = age
        self.balance = balance
        self.orders = []
        self.is_active = True
        self.log(f"Создана учётная запись: {self.name}")

    def to_json(self):
        data = {"class": self.__class__.__name__,
                 "data": {
                    "email": self.email,
                    "age": self.age,
                    "balance": self.balance,
                    "user_id": self.user_id,
                    "name": self.name,
                 }
                 }
        return json.dumps(data, ensure_ascii=False)

class UserCalculator():
    @staticmethod
    def calculate_total_spent(user: UserAccount) -> float:
        total = 0
        for order in user.orders:
            total += OrderCalculator.calculate_total(order)
        return total

    @staticmethod
    def apply_discount(user: UserAccount, strategy: DiscountStrategy):
        user.balance = strategy.apply(user.balance)

class UserValidator():
    @staticmethod
    def validate_user(user: UserAccount):
        """Валидация пользователя"""
        if not user.name:
            raise ValueError("Имя не может быть пустым")
        if user.age < 18:
            raise ValueError("Пользователь должен быть старше 18 лет")
        return True

class NotificationService(ABC):
    @abstractmethod
    def send(self, user):
        pass

class EmailNotification(NotificationService):
    def send(self, user):
        print(f"Отправка email на {user.email}: Добро пожаловать, {user.name}!")

class Database(ABC):
    def save_user(self, user: UserAccount):
        pass

class PostgresDatabase(Database):
    def save_user(self, user):
        print(f"Сохранение пользователя {user.user_id} в PostgreSQL")

class UserService():
    def __init__(self, notifier: NotificationService, database: Database):
        self.notifier = notifier
        self.database = database

    def register_user(self, user: UserAccount):
        UserValidator.validate_user(user)
        self.database.save_user(user)
        self.notifier.send(user)

    @staticmethod
    def generate_report(user: UserAccount):
        """Генерация отчета"""
        report = f"Пользователь: {user.name}\n"
        report += f"Email: {user.email}\n"
        report += f"Всего заказов: {len(user.orders)}\n"
        report += f"Потрачено: {UserCalculator.calculate_total_spent(user)}\n"
        print(report)
        return report

