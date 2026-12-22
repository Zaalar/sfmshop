import sys
from pathlib import Path


sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.models.order import Order
from src.models.order_factory import OrderFactory
from src.models.delivery_strategy import StandardDelivery
from src.models.payment import Payment, CardPayment, PayPalPayment
from src.models.product import Product
from src.models.metaclasses import ModelMeta
from src.services.user_service import UserAccount


def process_advanced_order_system():
    """Демонстрация всех продвинутых концепций ООП"""

    product1 = Product("Монитор", 7000, 3)  
    product2 = Product("ЗУ", 100, 23)  
    user1 = UserAccount(1, "Иван", "ivan@test.ru", 30, 5000)
    order = OrderFactory.create_order([product1, product2], order_id=1, user=user1)

    delivery = StandardDelivery()
    delivery_cost = delivery.calculate_cost(5.0)

    order1 = Order(["Ноутбук", "Мышь"], order_id=2)
    order2 = Order(["Клавиатура"], order_id=3)

    print(len(order1))  # 2
    print("Ноутбук" in order1)
    order3 = order1 + order2
    orders = [order1, order2, order3]
    sorted_orders = sorted(orders)
    print("Порядок order_id после сортировки:", [o.order_id for o in sorted_orders])
    filtered_orders = [o for o in orders if len(o) > 1]  # Фильтрация через __len__
    print("Заказы длиннее 1 позиции:", [o.order_id for o in filtered_orders])

    payments = [CardPayment(1000), PayPalPayment(500, "ivan@test.ru")]
    for payment in payments:  # Полиморфизм: один интерфейс, разные реализации
        print(payment.process())
    print(payments[0].to_json())  # Сериализация платежа
    
    order_json = order.to_dict()
    print(ModelMeta._registry)
    
    product3 = Product("Ноутбук", 1000, 10)

    # Демонстрация кэширования CachedProperty: второй раз без "Вычисление..."
    print(product3.total_value)
    print(product3.total_value)

    payments[0].log("Платеж обработан")

    print(len(order))
    print(product1 in order)  # Проверка наличия товара из заказа
    print(CardPayment.mro())
    return {
        "order": order_json,
        "delivery_cost": delivery_cost,
        "product": product3.to_dict()
    }


if __name__ == "__main__":
    print(process_advanced_order_system())