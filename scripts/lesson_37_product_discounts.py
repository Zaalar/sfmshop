import sys
from pathlib import Path


sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.models.product import DiscountStrategy, FixedDiscount, PercentDiscount, Product
from src.services.product_calculator import ProductCalculator



class VIPDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price * 0.85


def main():
    product = Product("Ноутбук", 1000)

    # 1. Без скидки
    print(ProductCalculator.calculate_price(product))

    # 2. Процентная скидка 10% -> 900.0
    print(ProductCalculator.calculate_price(product, PercentDiscount(10)))

    # 3. Фиксированная скидка 100 -> 900
    print(ProductCalculator.calculate_price(product, FixedDiscount(100)))

    # 4. Фиксированная скидка больше цены (1500) -> 0
    print(ProductCalculator.calculate_price(product, FixedDiscount(1500)))

    # 5. Новая стратегия скидки (15%) -> 850.0
    print(ProductCalculator.calculate_price(product, VIPDiscount()))


if __name__ == "__main__":
    main()