import time
from src.database.connection import get_connection
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_REPEATABLE_READ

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
            cur.execute("SELECT balance FROM users WHERE id = %s", (from_user_id,))
            if cur.fetchone()[0] < amount:
                raise ValueError("Недостаточно средств")
            cur.execute("UPDATE users SET balance = balance - %s WHERE id = %s", (amount, from_user_id))
            cur.execute("UPDATE users SET balance = balance + %s WHERE id = %s", (amount, to_user_id))
            cur.execute("SELECT balance FROM users WHERE id = %s", (from_user_id,))
            if cur.fetchone()[0] < 0:
                raise ValueError("Недостаточно средств")
            return True

def generate_sales_report(start_date):
    with get_connection() as conn:
        conn.set_isolation_level(ISOLATION_LEVEL_REPEATABLE_READ)

def read_user_balance(user_id):
    '''READ COMMITTED - одноразовое чтение, 
    устаревание на секунды некритично, 
    не мешает другим транзакциям'''
    with get_connection() as conn:
        conn.set_isolation_level(psycopg2.extensions.ISOLATION_LEVEL_READ_COMMITTED)
        with conn.cursor() as cur:
            cur.execute("SELECT balance FROM users WHERE id = %s", (user_id,))
            balance = cur.fetchone()[0]
            return balance
        
def calculate_total_revenue():
    '''REPEATABLE READ - (сумма выручки) не должна меняться между чтениями'''
    with get_connection() as conn:
        conn.set_isolation_level(psycopg2.extensions.ISOLATION_LEVEL_REPEATABLE_READ)
        with conn.cursor() as cur:
            cur.execute("SELECT SUM(total) FROM orders")
            revenue = cur.fetchone()[0]
            return revenue
        
def critical_financial_operation(from_user_id, to_user_id, amount):
    """SERIALIZABLE - финансовая операция, параллельные транзакции
     должны вести себя как последовательные"""
    with get_connection() as conn:
        conn.set_isolation_level(psycopg2.extensions.ISOLATION_LEVEL_SERIALIZABLE)
        with conn.cursor() as cur:
            cur.execute("SELECT balance FROM users WHERE id = %s", (from_user_id,))
            if cur.fetchone()[0] < amount:
                raise ValueError("Недостаточно средств")
            cur.execute("UPDATE users SET balance = balance - %s WHERE id = %s", (amount, from_user_id))
            cur.execute("UPDATE users SET balance = balance + %s WHERE id = %s", (amount, to_user_id))
            cur.execute("SELECT balance FROM users WHERE id = %s", (from_user_id,))
            if cur.fetchone()[0] < 0:
                raise ValueError("Недостаточно средств")
            return True

def measure_index_performance():
    """Измерение производительности запросов с индексами"""
    with get_connection() as conn:
        with conn.cursor() as cur:
            start_time_1 = time.perf_counter()
            cur.execute(
            "SELECT * FROM products WHERE name = %s",
            ("Ноутбук",)
        )
            order1 = cur.fetchall()
            end_time_1 = time.perf_counter()
            execution_time_1 = end_time_1 - start_time_1
            print(f"время без индекса - {execution_time_1}")
            cur.execute("CREATE INDEX IF NOT EXISTS idx_products_name ON products(name);")
            start_time_2 = time.perf_counter()
            cur.execute(
            "SELECT * FROM products WHERE name = %s",
            ("Ноутбук",)
        )
            order2 = cur.fetchall()
            end_time_2 = time.perf_counter()
            execution_time_2 = end_time_2 - start_time_2
            print(f"время с индексом - {execution_time_2}")
            result = execution_time_1 / execution_time_2
            print(f"коэффициент - {result:.2f}")
            print("Замечание: на малой таблице замер искажают прогрев кэша "
                  "(второй запрос читает из памяти) и то, что планировщик "
                  "postgres может выбрать Seq Scan вместо Index Scan - "
                  "читать всю маленькую таблицу дешевле, чем лазить в индекс.")
            return result
