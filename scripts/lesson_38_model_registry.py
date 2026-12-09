import sys
from pathlib import Path


sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.models.metaclasses import ModelMeta
from src.models.product import Product
from src.models.order import Order
from src.models.user import User



def main():
    print("Зарегистрированные классы:")
    for name, cls in sorted(ModelMeta._registry.items()):
        print(f"  {name}: {cls}")

    print("Order" in ModelMeta._registry)  # True  — проверка: 'Order' есть в реестре (in по словарю)
    print("OrderCalculator" in ModelMeta._registry)  # False — проверка: 'OrderCalculator' в реестре нет
    print(hasattr (Product, "to_dict"), hasattr(Order, "to_dict"), hasattr(User, "to_dict"))
    print(User("Иван", "ivan@test.ru").to_dict())

if __name__ == "__main__":
    main()
