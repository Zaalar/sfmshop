# # Файл scripts/lesson_39_oneof.py
# Создай в scripts/lesson_39_oneof.py дескриптор OneOf,
# который разрешает присваивать полю только значения из заданного набора 
# (передаётся в __init__ как *allowed). Используй метод __set_name__, 
# чтобы дескриптор сам узнавал имя поля и хранил значение в "_" + name. 
# Применить его к полю status класса Order, разрешив только "new", "paid", 
# "shipped", "cancelled"; при недопустимом значении __set__ должен бросать ValueError.


class OneOf:
    """Дескриптор: разрешает только значения из заданного набора"""

    def __init__(self, *allowed):
        self.allowed = set(allowed)

    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self.name
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        if value not in self.allowed:
            raise ValueError(f"недопустимое имя")
        setattr(instance, self.storage, value)


class Order:
    # status = OneOf(...)  # объяви поле через дескриптор

    def __init__(self, order_id, status):
        self.order_id = order_id
        self.status = status