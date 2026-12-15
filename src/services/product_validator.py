from src.models.product import Product


class ProductValidator:
    @staticmethod 
    def validate(product: Product) -> bool:
        if product is None:
            raise ValueError("товар не может быть пустым")
        if not product.name:
            raise ValueError("Имя товара не может быть пустым")
        if product.price < 0:
            raise ValueError("Цена товара не может быть отрицательной")
        if product.quantity < 0:
            raise ValueError("Количество товара не может быть отрицательным")
        return True


if __name__ == "__main__":
    p1 = Product("Ноутбук", 1000, 10)
    print(ProductValidator.validate(p1))
    p2 = Product("", 500, 2)
    try:
        ProductValidator.validate(p2)
    except ValueError as e:
        print(e)
    try:
        p3 = Product("Клавиатура", 500, -2)
    except ValueError as e:
        print(e)