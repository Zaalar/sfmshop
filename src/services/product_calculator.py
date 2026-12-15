from src.models.product import Product, DiscountStrategy


class ProductCalculator:
    @staticmethod
    def get_total_price(product: Product) -> float:
        return product.price * product.quantity

    @staticmethod
    def calculate_price(product: Product, discount: DiscountStrategy | None = None) -> float:
        if discount is None:
            return product.price
        return discount.apply(product.price)