from src.models.product import DiscountStrategy
from src.models.descriptors import EmailDescriptor, AgeDescriptor, PositiveNumber
from src.models.mixins import LoggableMixin, SerializableMixin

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

class UserCalculator():
    @staticmethod
    def calculate_total_spent(user: UserAccount) -> float:
        total = 0
        for order in user.orders:
            total += order.calculate_total()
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

class UserService():
    @staticmethod
    def send_welcome_email(user: UserAccount):
        """Отправка приветственного email"""
        print(f"Отправка email на {user.email}: Добро пожаловать, {user.name}!")

    @staticmethod
    def save_to_database(user: UserAccount):
        """Сохранение в БД"""
        print(f"Сохранение пользователя {user.user_id} в MySQL")

    @staticmethod
    def generate_report(user: UserAccount):
        """Генерация отчета"""
        report = f"Пользователь: {user.name}\n"
        report += f"Email: {user.email}\n"
        report += f"Всего заказов: {len(user.orders)}\n"
        report += f"Потрачено: {UserCalculator.calculate_total_spent(user)}\n"
        print(report)
        return report