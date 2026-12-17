def get_user_balance(user_id):
    balance = 1000
    return balance

def save_order_to_db(user_id, items, final_total):
    return 1

def get_user_email(user_id):
    email = f"user{user_id}@gmail.com"
    return email

def send_email(user_id, final_total, user_email):
    return (user_email, f"Заказ #{user_id} оформлен на сумму {final_total}")

def validate_order_data(order_data):
    if not order_data.get("user_id"):
        raise ValueError("Нет user_id")
    if not order_data.get("items"):
        raise ValueError("Нет товаров")
    if len(order_data.get("items", [])) == 0:
        raise ValueError("Список товаров пуст")
    

def calculate_order_total(items):
    total = 0
    for item in items:
        if not item.get("price"):
            raise ValueError("Нет цены товара")
        if not item.get("quantity"):
            raise ValueError("Нет количества")
        if item["price"] < 0:
            raise ValueError("Цена не может быть отрицательной")
        if item["quantity"] <= 0:
            raise ValueError("Количество должно быть положительным")
        total += item["price"] * item["quantity"]
    return total

def calculate_discount(total):
    discount = 0
    if total > 10000:
        discount = 0.15
    elif total > 5000:
        discount = 0.10
    elif total > 1000:
        discount = 0.05
    return discount

def check_user_balance(user_id, final_total):
    user_balance = get_user_balance(user_id)
    if user_balance < final_total:
        raise ValueError("Недостаточно средств")
    return final_total
    

def create_order(user_id, items, final_total):
    order_id = save_order_to_db(user_id, items, final_total)
    return order_id

def notify_user(user_id, final_total):
    user_email = get_user_email(user_id)
    send_email(user_id, final_total, user_email)
    return user_email

def orders(order_id: int, final_total: int, discount: float, user_id: int, items: list):
    order_data = {
        "order_id": order_id,
        "total": final_total,
        "discount": discount,
        "user_id": user_id,
        "items": items
    }
    return order_data

def process_order(order_data):
    validate_order_data(order_data)
    total = calculate_order_total(order_data["items"])
    discount = calculate_discount(total)
    final_total = total * (1 - discount)
    check_user_balance(order_data["user_id"], final_total)
    order_id = create_order(order_data["user_id"], order_data["items"], final_total)
    notify_user(order_data["user_id"],  final_total)
    print(f"Заказ {order_id} обработан: пользователь {order_data["user_id"]}, сумма {final_total}")
    return {"order_id": order_id, "total": final_total, "discount": discount}

# items = [
#         {"price": 1000, "quantity": 2}, 
#         {"price": 500,  "quantity": 1},
#     ]
# print (orders(1, 500, 1, 1, items))
# print(f"Заказ {order_id} обработан: пользователь {order_data['user_id']}, сумма {final_total}")