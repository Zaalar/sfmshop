# бутстрэп sys.path — как в прошлых скриптах
from src.models.metaclasses import ModelMeta

class WithoutToDict(metaclass=ModelMeta):
    pass

class WithOwnToDict(metaclass=ModelMeta):
    def to_dict(self):
        return {"custom": True}

print(WithoutToDict().to_dict())   # ожидаем: словарь из __dict__ (пустой {})
print(WithOwnToDict().to_dict())   # ожидаем: {'custom': True} — свой метод НЕ перекрыт