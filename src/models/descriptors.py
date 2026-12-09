class PositiveNumber:
    def __init__(self, attr_name):
        self.attr_name = attr_name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.attr_name]

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError(f"{self.attr_name} не может быть отрицательным")
        setattr(instance, self.attr_name, value)