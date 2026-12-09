# Файл src/models/metaclasses.py

class ModelMeta(type):
    """Метакласс для автоматического добавления методов"""
    _registry = {}
    def __new__(cls, name, bases, attrs):
        """Вызывается при создании класса"""
        def to_dict(self):
            return {k.lstrip("_"): v for k, v in self.__dict__.items()}
        if "to_dict" not in attrs and not any(hasattr(base, 'to_dict') for base in bases):
            attrs["to_dict"] = to_dict
        new_class = super().__new__(cls, name, bases, attrs)
        if name != "Model":
            cls._registry[name] = new_class
        return new_class

