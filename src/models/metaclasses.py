# Файл src/models/metaclasses.py

class ModelMeta(type):
    """Метакласс для автоматического добавления методов"""
    def __new__(cls, name, bases, attrs):
        """Вызывается при создании класса"""
        def to_dict(self):
            return self.__dict__
        if "to_dict" not in attrs and not any(hasattr(base, 'to_dict') for base in bases):
            attrs["to_dict"] = to_dict
        return super().__new__(cls, name, bases, attrs)

