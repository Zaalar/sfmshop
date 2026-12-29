# Файл scripts/lesson_41_revenue_report.py
import sqlite3


def setup_database():
    conn = sqlite3.connect(":memory:")
    conn.execute("PRAGMA foreign_keys = ON")

    conn.executescript(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        );

        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            price REAL NOT NULL CHECK (price >= 0)
        );

        CREATE TABLE orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            product_id INTEGER NOT NULL REFERENCES products(id) ON DELETE RESTRICT,
            quantity INTEGER NOT NULL CHECK (quantity > 0)
        );
        """
    )
    conn.commit()
    return conn


def seed(conn):
    users = [
        ("Анна Смирнова", "anna@example.com"),
        ("Иван Петров", "ivan@example.com"),
        ("Мария Соколова", "maria@example.com"),
    ]
    products = [
        ("Клавиатура", 4500.0),
        ("Мышь", 1800.0),
        ("Монитор", 24000.0),
    ]
    orders = [
        (1, 1, 1),  # Анна: 1 * 4500
        (1, 2, 2),  # Анна: 2 * 1800
        (2, 3, 1),  # Иван: 1 * 24000
        (3, 2, 1),  # Мария: 1 * 1800
    ]

    with conn:
        conn.executemany(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            users,
        )
        count = conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO products (title, price) VALUES (?, ?)",
                products,
            )
            conn.executemany(
                "INSERT INTO orders (user_id, product_id, quantity) VALUES (?, ?, ?)",
                orders,
            )

def report(conn):
    rows = conn.execute(
        """
        SELECT users.name, SUM(products.price * orders.quantity)
        FROM users
        LEFT JOIN orders ON orders.user_id = users.id
        LEFT JOIN products ON products.id = orders.product_id
        GROUP BY users.name
        ORDER BY SUM(products.price * orders.quantity) DESC
"""
    ).fetchall()
    for name, revenue in rows:
        print(f"{name}: {revenue:.2f}")



if __name__ == "__main__":
    conn = setup_database()
    seed(conn)
    report(conn)
    conn.close()