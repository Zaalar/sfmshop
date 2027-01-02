from datetime import datetime
import json
from src.cache.redis_client import get_redis
from src.database.queries import get_all_products_from_db, get_product_by_id_from_db

CACHE_KEY = "products"
TTL = 300
PRODUCT_TTL = 86400      # кеш товара: 24 часа
SESSION_TTL = 86400      # сессия: 24 часа


def get_cached_products():
    """Получение списка товаров с кэшированием"""
    redis_client = get_redis()
    cached = redis_client.get(CACHE_KEY)
    if cached is not None:
        return json.loads(cached)

    products = get_all_products_from_db()
    redis_client.setex(CACHE_KEY, TTL, json.dumps(products))

    return products


def get_cached_product(product_id):
    """Товар по id с кэшированием. None, если товара нет ни в кеше, ни в БД."""
    redis_client = get_redis()
    cache_key = f"product:{product_id}"
    cached = redis_client.get(cache_key)
    if cached is not None:
        return json.loads(cached)

    product = get_product_by_id_from_db(product_id)
    if product is None:
        return None                      # отсутствие товара не кешируем

    redis_client.setex(cache_key, PRODUCT_TTL, json.dumps(product))
    return product


def create_user_session(user_id, session_token):
    """Создание сессии пользователя в Redis с TTL 24 часа."""
    redis_client = get_redis()
    session_key = f"session:{session_token}"
    session_data = {
        "user_id": user_id,
        "created_at": datetime.now().isoformat(),
    }
    redis_client.setex(session_key, SESSION_TTL, json.dumps(session_data))
    return session_token


def get_user_session(session_token):
    """Данные сессии или None, если сессии нет или истекла."""
    redis_client = get_redis()
    session_key = f"session:{session_token}"
    cached = redis_client.get(session_key)
    if cached is None:
        return None
    return json.loads(cached)


def delete_user_session(session_token):
    """Удаление сессии (выход пользователя)."""
    redis_client = get_redis()
    session_key = f"session:{session_token}"
    redis_client.delete(session_key)
