# Файл scripts/lesson_44_place_order.
import sqlite3


def setup_db():
    """Создаёт in-memory БД SFMShop: баланс пользователя и склад с CHECK >= 0."""
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, balance INTEGER CHECK (balance >= 0))")
    cur.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, quantity INTEGER CHECK (quantity >= 0))")
    cur.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, total INTEGER)")
    cur.execute("INSERT INTO users (id, balance) VALUES (1, 1000)")
    cur.execute("INSERT INTO products (id, quantity) VALUES (5, 3)")
    conn.commit()
    return conn


def place_order(conn, user_id, product_id, quantity, total):
    try:
        conn.execute("UPDATE users SET balance = balance - ? WHERE id = ?", (total, user_id))
        conn.execute("UPDATE products SET quantity = quantity - ? WHERE id = ?", (quantity, product_id))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.rollback()
        raise

def snapshot(conn):
    balance = conn.execute("SELECT balance FROM users WHERE id = 1").fetchone()[0]
    quantity = conn.execute("SELECT quantity FROM products WHERE id = 5").fetchone()[0]
    order_count = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    return (balance, quantity, order_count)



# --- Демонстрация ---
conn = setup_db()
print("Начало:", snapshot(conn))

# Заказ 1: 2 единицы за 600 — денег и товара хватает
place_order(conn, 1, 5, 2, 600)
print("После заказа 1 (2 шт за 600):", snapshot(conn))

# Заказ 2: 3 единицы за 300 — денег хватает, товара нет (осталась 1)
try:
    place_order(conn, 1, 5, 3, 300)
    print("ОШИБКА ДЕМО: заказ 2 прошёл, CHECK не сработал")
except sqlite3.IntegrityError:
    print("Заказ 2 отклонён CHECK-ограничением -> rollback всей транзакции")
print("После отката заказа 2:", snapshot(conn))