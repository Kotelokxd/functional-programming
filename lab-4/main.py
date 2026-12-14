from functools import partial


PRODUCTS = (
    {"name": "Телефон", "category": "electronics"},
    {"name": "Стол", "category": "furniture"},
    {"name": "Ноутбук", "category": "electronics"},
    {"name": "Наушники", "category": "electronics"},
    {"name": "Диван", "category": "furniture"},
)

NUMBERS = (5, 12, 3, 25, 8, 15)


# Уровень 1
filter_by = lambda key: lambda value: lambda items: list(
    filter(lambda item: item[key] == value, items)
)


# Уровень 2
filter_by_category = partial(
    lambda key, value: filter_by(key)(value),
    "category",
)


# Уровень 3
greater_than = lambda threshold: lambda x: x > threshold


print("Мебель:", filter_by("category")("furniture")(PRODUCTS))
print("Электроника:", filter_by_category("electronics")(PRODUCTS))
print("Уровень 3:", list(filter(greater_than(10), NUMBERS)))
