class PositiveNumber:
    def __init__(self, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError(f"{self.name} не может быть отрицательным")
        setattr(instance, self.name, value)

# Файл src/models/descriptors.py
class CachedProperty:
    """Дескриптор для кэширования вычисляемых свойств"""

    def __init__(self, func):
        self.func = func
        self.name = func.__name__

    def __get__(self, instance, owner):
        if instance is None:
            return self
        if self.name not in instance.__dict__:
            result = self.func(instance)
            instance.__dict__[self.name] = result
        return instance.__dict__[self.name]

class EmailDescriptor:
    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if "." not in value and "@" not in value:
            raise ValueError(f"Неверный формат email")
        instance.__dict__[self.name] = value

class AgeDescriptor:
    def __set_name__(self, owner, name):
        self.name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if value < 0 or value > 150:
            raise ValueError(f"Возраст должен быть от 0 до 150")
        instance.__dict__[self.name] = value