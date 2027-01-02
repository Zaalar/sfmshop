# Файл scripts/lesson_49_simple_cache.py
import json
import time
from src.database.queries import get_all_products_from_db

class SimpleCache:
    """Учебная модель Redis: key-value хранилище в памяти с TTL."""

    def __init__(self):
        self._store = {}  # key -> (value, expire_at)

    def setex(self, key, ttl_seconds, value):
        expire_at = time.monotonic() + ttl_seconds
        self._store[key] = (value, expire_at)

    def get(self, key):
        if key not in self._store:
            return None
        value, expire_at = self._store[key]
        if key in self._store and time.monotonic() >= expire_at:
            del self._store[key]
            return None
        
        return value

    def delete(self, key):
        if key in self._store:
            del self._store[key]
            return None

DB_HITS = 0
cache = SimpleCache()

def get_cached_products():
    """Сначала кэш, при промахе — БД и запись в кэш."""
    global DB_HITS
    cached = cache.get("products")
    if cached is not None:
        print("HIT")
        return json.loads(cached)
    print("MISS")
    DB_HITS += 1
    products = get_all_products_from_db()
    cache.setex("products", 300, json.dumps(products))
    return products

if __name__ == "__main__":
    # Сценарий A: промах — кеш пуст
    get_cached_products()
    # ожидаем: MISS, обращений к БД: 1

    # Сценарий B: попадание — ключ уже в кеше
    get_cached_products()
    # ожидаем: HIT, обращений к БД: 1 (не выросло)

    # Сценарий C: инвалидация — ключ удалён вручную
    cache.delete("products")
    get_cached_products()
    # ожидаем: MISS, обращений к БД: 2, кеш снова заполнен

    # Сценарий D: истечение TTL
    get_cached_products()
    # ожидаем: HIT, обращений к БД: 2 (запись ещё жива)

    # перекладываем то же значение с коротким TTL
    cache.setex("products", 2, cache.get("products"))
    time.sleep(3)                     # ждём дольше TTL

    get_cached_products()
    # ожидаем: MISS (TTL истёк), обращений к БД: 3

    print(f"Обращений к БД: {DB_HITS}")