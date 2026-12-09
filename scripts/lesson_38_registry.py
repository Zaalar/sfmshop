# Файл scripts/lesson_38_registry.py
# Напиши метакласс RegistryMeta, который при создании класса автоматически кладёт 
# его в общий реестр RegistryMeta._registry (ключ — имя класса, значение — сам класс). 
# Имя ModelMeta уже занято метаклассом из задания 1 — у него другая обязанность, 
# добавлять to_dict(), поэтому реестр делаем отдельным метаклассом. Базовый класс Model 
# в реестр попадать не должен. Создай модели SFMShop Product, Order и User, 
# унаследовав их от Model, и выведи содержимое реестра,
# как показано в ожидаемом результате. Файл: scripts/lesson_38_registry.py.
       
class RegistryMeta(type):
    """Метакласс, который автоматически регистрирует классы моделей в реестре"""
    _registry = {}

    def __new__(cls, name, bases, attrs):
        new_class = super().__new__(cls, name, bases, attrs)
        if name != "Model":
            cls._registry[name] = new_class
        return new_class

class Model(metaclass=RegistryMeta):
    pass

class Order(Model):
    def __init__(self, products, order_id, user):
        self.products = products
        self.order_id = order_id
        self.user = user

class User(Model):
    def __init__(self, name, email):
        self.name = name
        self._email = email

class Product(Model):
    def __init__(self, name, id):
        self.name = name
        self.id = id

print(RegistryMeta._registry)