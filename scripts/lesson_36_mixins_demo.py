import sys
from pathlib import Path

# Корень проекта в sys.path, чтобы импорт src.* работал при запуске файла напрямую
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.models.product import Product

class DiscountableMixin:
    def apply_discount(self, percent):
        if percent <= 0 or percent >= 100:
            raise ValueError (f"Ошибка: Процент скидки должен быть от 0 до 100")
        discounted_price = self.price * (1 - percent / 100)
        return round(discounted_price, 2)

class DictSerializableMixin:
    """Миксин для представления объекта в виде словаря"""
    def to_dict(self):
        return {"class": self.__class__.__name__, "data": self.__dict__}

class DiscountableProduct(DiscountableMixin, DictSerializableMixin, Product):  # подключи оба миксина через множественное наследование
    """Тот же Product из src/models/product.py плюс два умения из этого файла"""
    pass

product = DiscountableProduct("Ноутбук", 1000, 5)
print(product.apply_discount(15))
print(float(product.price))
print(product.to_dict())

try:
    product.apply_discount(110)
except ValueError as error:
    print(error)

print([cls.__name__ for cls in DiscountableProduct.mro()])