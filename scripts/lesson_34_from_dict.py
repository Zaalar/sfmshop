from src.models.product import PercentDiscount, Product
from src.services.product_calculator import ProductCalculator



raw_products = [
    {"name": "Ноутбук", "price": 1000, "quantity": 10},
    {"name": "Мышь", "price": 500, "quantity": 20},
    {"name": "Клавиатура", "price": 800, "quantity": 5},
]

for item in raw_products:
    product = Product.from_dict(item)
    discounted = ProductCalculator.calculate_price(product, PercentDiscount(25))
    print(f"{product.name}: {product.price} -> {discounted} при скидке 25%")
