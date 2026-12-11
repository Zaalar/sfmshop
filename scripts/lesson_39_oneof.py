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
        # кто self, кто instance
        self.allowed = set(allowed)

    def __set_name__(self, owner, name):
        # кто self, кто instance
        self.attr_name = "_" + name

    def __get__(self, instance, owner):
        # кто self, кто instance
        if instance is None:
            return self
        return instance.__dict__[self.attr_name]

    def __set__(self, instance, value):
        # кто self, кто instance
        if value not in self.allowed:
            raise ValueError (f"Недопустимое значение: {value}. Разрешено: {self.allowed}")
        setattr(instance, self.attr_name, value)


class Order:
    status = OneOf("new", "paid", "shipped", "cancelled")

    def __init__(self, order_id, status):
        self.order_id = order_id
        self.status = status
        
order = Order(1, "new")
print(order.status)          # ожидаем: new

try:
    Order(2, "unknown")
except ValueError as e:
    print(e)                 # текст ошибки с набором разрешённых значений