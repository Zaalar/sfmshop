from sqlalchemy import select
from sqlalchemy.orm import joinedload
from src.database.models import User, Order
from src.database.connection import get_session
from src.database.connection import get_connection

def get_all_products_from_db():
    """Возвращает список товаров из БД в виде списка словарей."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, price, quantity FROM products")
        rows = cursor.fetchall()
        products = [{"id": row[0], "name": row[1], "price": float(row[2]), "quantity": row[3]} for row in rows]
    return products


def get_product_by_id_from_db(product_id):
    """Возвращает один товар из БД как словарь или None, если товара нет."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, name, price, quantity FROM products WHERE id = %s",
            (product_id,),
        )
        row = cursor.fetchone()

    if row is None:
        return None
    return {"id": row[0], "name": row[1], "price": float(row[2]), "quantity": row[3]}




def get_user_orders(user_id):
    """Получение заказов пользователя через ORM"""
    session = get_session()
    try:
        user = session.execute(select(User).where(User.id == user_id)).scalar_one_or_none()
        if user is None:
            return []
        return [{"id": order.id, "total": float(order.total)} for order in user.orders]
    finally:
        session.close()

def create_order(user_id, total):
    """Создание заказа"""
    session = get_session()
    try:
        order = Order(user_id=user_id, total=total)
        session.add(order)
        session.commit()
        order_id = order.id
        return order_id
    finally:
        session.close()



def get_all_orders_with_users():
    """Все заказы с данными пользователей"""
    session = get_session()
    try:
        stmt = select(Order).options(joinedload(Order.user))
        orders = session.execute(stmt).scalars().all()
        return [{"id":order.id, "total":float(order.total), "user_name":order.user.name, "user_email":order.user.email} for order in orders]
    finally:
        session.close()
