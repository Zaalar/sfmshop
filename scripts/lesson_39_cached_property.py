import sys
from pathlib import Path


sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.models.product import Product

p1 = Product("Ноутбук", 1000, 10)
print(p1.total_value)
print(p1.total_value)

p2 = Product("Мышь", 500, 2)
print(p2.total_value)
print(p2.total_value)