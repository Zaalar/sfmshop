import functools
import time
from collections.abc import Callable, Iterator

from src.models.product import Product
from src.services.product_calculator import ProductCalculator


def measure_time(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} выполнена за {elapsed:.4f} сек")
        return result

    return wrapper


def order_products_gen(orders: list) -> Iterator[float]:
    for order in orders:
        for product in order.products:
            yield ProductCalculator.get_total_price(product)


@measure_time
def calculate_total_orders_optimized(orders: list) -> float:
    return sum(order_products_gen(orders))


def find_product_in_list(products: list, product_id: int) -> Product | None:
    for product in products:
        if product.id == product_id:
            return product
    return None


def find_product_in_dict(catalog: dict, product_id: int) -> Product | None:
    return catalog.get(product_id)


def _make_test_product(i: int) -> Product:
    product = Product(name=f"Product{i}", price=100 + i, quantity=i % 10 + 1)
    product.id = i
    return product


def create_test_products(count: int) -> list[Product]:
    return [_make_test_product(i) for i in range(count)]


def create_products_catalog(products: list[Product]) -> dict[int, Product]:
    return {product.id: product for product in products}


def benchmark_optimizations(tests: list[tuple[str, Callable, Callable]]) -> dict:
    """Замер: линейный поиск в списке и поиск в словаре"""
    product_id = 500
    repeats = 1000
    results = {}
    for name, before, after in tests:
        before(product_id)
        after(product_id)
        times_before = []
        for _ in range(repeats):
            t0 = time.perf_counter()
            before(product_id)
            t1 = time.perf_counter()
            times_before.append(t1 - t0)

        times_after = []
        for _ in range(repeats):
            t0 = time.perf_counter()
            after(product_id)
            t1 = time.perf_counter()
            times_after.append(t1 - t0)

        avg_before = sum(times_before) / len(times_before)
        avg_after = sum(times_after) / len(times_after)
        speedup = avg_before / avg_after if avg_after > 0 else 0.0
        results[name] = {"before": avg_before, "after": avg_after, "speedup": speedup}
    return results
