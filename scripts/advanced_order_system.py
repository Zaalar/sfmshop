import sys
from pathlib import Path


sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.models.order import Order
from src.models.order_factory import OrderFactory
from src.models.delivery_strategy import StandardDelivery
from src.models.payment import Payment, CardPayment
from src.models.product import Product
from src.models.metaclasses import ModelMeta
from src.services.user_service import UserAccount


def process_advanced_order_system():
    """Демонстрация всех продвинутых концепций ООП"""
    
    # 1. Factory для создания заказов
    product1 = Product("Монитор", 7000, 3)  
    product2 = Product("ЗУ", 100, 23)  
    user1 = UserAccount(1, "Иван", "ivan@test.ru", 30, 5000)
    order = OrderFactory.create_order([product1, product2], order_id=1, user=user1)
    
    # 2. Strategy для расчета доставки
    delivery = StandardDelivery()
    delivery_cost = delivery.calculate_cost(5.0)

    order1 = Order(["Ноутбук", "Мышь"], order_id=2)
    order2 = Order(["Клавиатура"], order_id=3)

    print(len(order1))  # 2
    print("Ноутбук" in order1)  # True
    order3 = order1 + order2  # Объединение заказов
    sorted_orders = sorted([order2, order1])
    
    # 3. Полиморфизм для платежей
    payment = CardPayment(1000)
    print(payment.process())
    
    # 4. Метакласс для сериализации
    order_json = order.to_dict()
    print(ModelMeta._registry)
    
    # 5. Дескрипторы для валидации
    product3 = Product("Ноутбук", 1000, 10)  # Автоматическая валидация
    
    # 6. Миксины для логирования
    payment.log("Платеж обработан")
    
    # 7. Магические методы
    print(len(order))  # Количество товаров
    print("Ноутбук" in order)  # Проверка наличия
    print(CardPayment.mro())
    return {
        "order": order_json,
        "delivery_cost": delivery_cost,
        "product": product3.to_dict()
    }


if __name__ == "__main__":
    print(process_advanced_order_system())