from src.models.product import DiscountStrategy


class OrderCalculator:
    @staticmethod
    def calculate_total(order: "Order") -> float:
        total = 0
        for item in order.products:
            total += item.price * item.quantity
        return total

    @staticmethod
    def apply_discount(order: "Order", discount: DiscountStrategy) -> float:
        total = OrderCalculator.calculate_total(order)
        return discount.apply(total)
