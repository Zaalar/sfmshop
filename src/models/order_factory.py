from src.models.order import Order
from src.services.order_validator import OrderValidator

class OrderFactory:
    """Фабрика для создания заказов"""
    @staticmethod
    def create_order(products, order_id, user):
        order = Order(products, order_id, user)
        OrderValidator.validate(order)
        return order
    
    @classmethod
    def create_order_from_dict(cls, data):
        """Создание заказа из словаря"""
        return cls.create_order(
            data["order_id"],
            data["items"],
            data["user"]
        )