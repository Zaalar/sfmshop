"""Демонстрация: коллекция логов в MongoDB, документы разной структуры."""
from src.services.log_service import (
    save_log,
    get_log_by_id,
    get_logs_by_level,
    get_all_logs,
)

# Вставляем документы разной структуры — суть документной БД:
# схема не фиксирована, поля могут отличаться от документа к документу
id1 = save_log({"level": "INFO", "message": "Приложение запущено"})
id2 = save_log({"level": "ERROR", "message": "Не удалось подключиться к платёжному шлюзу",
                "metadata": {"gateway": "paypal", "retry": 3}})
id3 = save_log({"level": "INFO", "message": "Пользователь вошёл в систему",
                "user_id": 7})
id4 = save_log({"level": "WARNING", "message": "Мало места на диске",
                "metadata": {"disk": "C:", "free_mb": 512}})

print("Вставлены документы с id:", id1, id2, id3, id4, sep="\n  ")

print("\nВсе логи:")
for log in get_all_logs():
    print(" ", log)

print("\nТолько ERROR:")
for log in get_logs_by_level("ERROR"):
    print(" ", log)

print("\nЛог по id:", get_log_by_id(str(id1)))

print("\nНесуществующий уровень:", get_logs_by_level("DEBUG"))
