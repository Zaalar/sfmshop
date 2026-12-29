from src.database.connection import get_connection


def create_order(user_id, product_id, quantity, total):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT quantity FROM products WHERE id = %s", (product_id,))
            result = cur.fetchone()
            if result is None:
                raise ValueError("Товар не найден")
            if result[0] < quantity:
                raise ValueError("Недостаточно товара на складе")

            cur.execute(
                "INSERT INTO orders (user_id, total) VALUES (%s, %s) RETURNING id",
                (user_id, total),
            )
            order_id = cur.fetchone()[0]

            cur.execute(
                "UPDATE products SET quantity = quantity - %s WHERE id = %s",
                (quantity, product_id),
            )
        return order_id

def transfer_money(from_user_id, to_user_id, amount):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT balance FROM users WHERE id = %s FOR UPDATE", (from_user_id,))
            if cur.fetchone()[0] < amount:
                raise ValueError("Недостаточно средств")
            cur.execute("UPDATE users SET balance = balance - %s WHERE id = %s", (amount, from_user_id))
            cur.execute("UPDATE users SET balance = balance + %s WHERE id = %s", (amount, to_user_id))
            cur.execute("SELECT balance FROM users WHERE id = %s FOR UPDATE", (from_user_id,))
            if cur.fetchone()[0] < 0:
                raise ValueError("Недостаточно средств")
            return True
