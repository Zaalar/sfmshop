import json
from src.cache.redis_client import get_redis
from src.database.queries import get_all_products_from_db

CACHE_KEY = "products"
TTL = 300  # секунд


def get_cached_products():
    """Получение товаров с кэшированием"""
    redis_client = get_redis()
    cached = redis_client.get(CACHE_KEY)
    if cached is not None:
        return json.loads(cached)

    products = get_all_products_from_db()
    redis_client.setex(CACHE_KEY, TTL, json.dumps(products))

    return products