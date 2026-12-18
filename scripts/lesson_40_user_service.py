import sys
from pathlib import Path


sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.services.user_service import UserAccount, UserService, UserCalculator, UserValidator, EmailNotification, NotificationService, Database, PostgresDatabase
from src.models.product import Product, PercentDiscount, FixedDiscount
from src.models.order import Order, OrderCalculator

user1 = UserAccount(1, "Иван", "ivan@test.ru", 30, 2000)
notifier = EmailNotification()
database = PostgresDatabase()
service  = UserService(notifier = notifier, database = database)
service.register_user(user1)
product = Product("Ноутбук", 1000, 2)
order = Order([product], user=user1)
user1.orders.append(order)
print(OrderCalculator.calculate_total(order))
discount = UserCalculator()
discount.apply_discount(user1, PercentDiscount(10))
print(user1.balance)
discount.apply_discount(user1, FixedDiscount(100))
print(user1.balance)
service.generate_report(user1)
print(user1.to_json())
user2 = UserAccount(1, "Иван", "ivan@test.ru", 12, 2000)

try:
    service.register_user(user2)
except ValueError as e:
    print(f"Ошибка: {e}")
try:
    user3 = UserAccount(1, "Иван", "ivantest.ru", 43, 2000)
except ValueError as e:
    print(f"Ошибка: {e}")
