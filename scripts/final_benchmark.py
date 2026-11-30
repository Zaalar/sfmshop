from src.utils.calculations import (
    benchmark_optimizations,
    create_products_catalog,
    create_test_products,
    find_product_in_dict,
    find_product_in_list,
)

products = create_test_products(1000)
catalog = create_products_catalog(products)

tests = [
    (
        "поиск товара",
        lambda pid: find_product_in_list(products, pid),
        lambda pid: find_product_in_dict(catalog, pid),
    )  # после: поиск в словаре
]
results = benchmark_optimizations(tests)
for name, m in results.items():
    before_us = m["before"] * 1_000_000
    after_us = m["after"] * 1_000_000
    speedup = m["speedup"]
    print(
        f"{name}: до {before_us:.1f} мс, после {after_us:.1f} мс, ускорение {speedup:.2f}x"
    )
