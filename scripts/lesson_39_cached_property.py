import sys
from pathlib import Path


sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.models.product import Product
from src.services.product_calculator import ProductCalculator

p1 = Product("Ноутбук", 1000, 10)
print(ProductCalculator.get_total_price(p1))
print(ProductCalculator.get_total_price(p1))

p2 = Product("Мышь", 500, 2)
print(ProductCalculator.get_total_price(p2))
print(ProductCalculator.get_total_price(p2))