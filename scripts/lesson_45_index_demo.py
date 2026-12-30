# Файл scripts/lesson_45_index_demo.py
import sqlite3


def plan_uses_index(conn, sql, params):
    """Верни True, если в плане запроса встречается 'USING INDEX'."""
    plan = conn.execute(f"EXPLAIN QUERY PLAN {sql}", params).fetchall()
    for row in plan:
        if "USING INDEX" in row[3]:
            return True
    return False


def main():
    conn = sqlite3.connect(":memory:")
    # Таблица товаров
    conn.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, price INTEGER)")
    conn.executemany(
        "INSERT INTO products (id, name, price) VALUES (?, ?, ?)",
        [
            (1, "Монитор", 8000),
            (2, "Клавиатура", 1500),
            (3, "Мышь", 900),
            (4, "Ноутбук", 22000),
            (5, "Коврик", 400),
        ],
    )
    conn.commit()

    # Поисковый запрос — товар по имени (имя того, у кого id=4)
    search_sql = "SELECT id, name, price FROM products WHERE name = ?"
    search_params = ("Ноутбук",)

    print(f"До индекса, использует индекс: {plan_uses_index(conn, search_sql, search_params)}")

    conn.execute("CREATE INDEX idx_products_name ON products (name)")

    print(f"После индекса, использует индекс: {plan_uses_index(conn, search_sql, search_params)}")

    product = conn.execute(search_sql, search_params).fetchone()
    print(f"Найден товар id={product[0]}, цена={product[2]}")


if __name__ == "__main__":
    main()
