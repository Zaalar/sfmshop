# Проверка критериев ТЗ для ShoppingCart (src/models/cart.py)
# Запуск из корня проекта: python -m scripts.test_shopping_cart
# Каждая проверка — это assert: если условие ложно, программа падает
# с сообщением, какой именно критерий не выполнен.

from src.models.cart import ShoppingCart


def test_add_returns_new_cart_and_keeps_original():
    """Критерий 1: __add__ возвращает НОВУЮ корзину, исходную не меняет."""
    cart = ShoppingCart()
    new_cart = cart + "Ноутбук"

    assert new_cart is not cart, "__add__ должен вернуть НОВЫЙ объект корзины"
    assert len(cart) == 0, "Исходная корзина не должна измениться после +"
    assert len(new_cart) == 1, "В новой корзине должно быть 1 товар"


def test_len_counts_items():
    """Критерий 2: cart + товар работает, len(cart) считает через __len__."""
    cart = ShoppingCart()
    cart = cart + "Мышь"
    cart = cart + "Клавиатура"

    assert len(cart) == 2, f"Ожидалось 2 товара, получено {len(cart)}"


def test_iter_allows_for_loop():
    """Критерий 3: __iter__ позволяет перебирать товары в цикле for."""
    cart = ShoppingCart()
    cart = cart + "Мышь"
    cart = cart + "Клавиатура"

    collected = []
    for item in cart:          # именно цикл for, как в ТЗ
        collected.append(item)

    assert collected == ["Мышь", "Клавиатура"], (
        f"Цикл for должен отдать все товары по порядку, получено {collected}"
    )


def test_three_additions_len_is_three():
    """Критерий 4: после трёх добавлений len(cart) == 3."""
    cart = ShoppingCart()
    cart = cart + "Ноутбук"
    cart = cart + "Мышь"
    cart = cart + "Клавиатура"

    assert len(cart) == 3, f"Ожидалось 3 товара, получено {len(cart)}"


if __name__ == "__main__":
    test_add_returns_new_cart_and_keeps_original()
    test_len_counts_items()
    test_iter_allows_for_loop()
    test_three_additions_len_is_three()
    print("Все проверки ТЗ пройдены ✔")
