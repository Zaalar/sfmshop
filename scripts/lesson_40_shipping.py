# Файл scripts/lesson_40_shipping.py
from abc import ABC, abstractmethod


class ShippingStrategy(ABC):
    @abstractmethod
    def cost(self, weight: float) -> float:
        pass

class CourierShipping(ShippingStrategy):
    def cost(self, weight: float) -> float:
        return (300 + 50 * weight)

class PickupShipping(ShippingStrategy):
    def cost(self, weight: float) -> float:
        return 0.0

class PostShipping(ShippingStrategy):
    def cost(self, weight: float) -> float:
        return (200 + 20 * weight)
# Реализуй стратегии:
# CourierShipping: 300 + 50 * weight
# PickupShipping: 0.0
# PostShipping:   200 + 20 * weight


class ShippingCalculator:
    @staticmethod
    def calculate(weight: float, strategy: ShippingStrategy) -> float:
        return strategy.cost(weight)
        
order1 = ShippingCalculator.calculate(4.0, CourierShipping())
print(order1)

# Посчитай доставку для трёх заказов весом 4.0 кг и выведи результат