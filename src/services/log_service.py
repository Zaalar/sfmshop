from datetime import datetime

from bson import ObjectId
from pymongo import MongoClient

# Подключение к MongoDB
client = MongoClient('localhost', 27017)
db = client['sfmshop_logs']
logs_collection = db['logs']


def save_log(log_data):
    """Сохранение лога. Timestamp добавляется автоматически."""
    log_data["timestamp"] = datetime.now()
    result = logs_collection.insert_one(log_data)
    return result.inserted_id


def get_log_by_id(log_id):
    """Получение лога по ID"""
    log = logs_collection.find_one({"_id": ObjectId(log_id)})
    return log


def get_logs_by_level(level):
    """Все логи заданного уровня."""
    return list(logs_collection.find({"level": level}))


def get_all_logs():
    """Все логи коллекции."""
    return list(logs_collection.find())
