ORDERS = (
    {"id": 1, "total": 1200, "status": "оплачен"},
    {"id": 2, "total": 3500, "status": "в обработке"},
    {"id": 3, "total": 800, "status": "доставлен"},
)
DELIVERY_COST = 300

MAP = lambda func: lambda items: map(func, items)
FILTER = lambda predicate: lambda items: filter(predicate, items)
FIRST = lambda items: next(iter(items), None)
FIELD = lambda key: lambda record: record[key]
IDENTITY = lambda value: value


# Уровень 1
get_total = FIELD("total")
totals = lambda orders: list(MAP(get_total)(orders))


# Уровень 2
class OptionalBox:
    of = staticmethod(lambda value: lambda: value)

    map = staticmethod(
        lambda func: lambda box: lambda: FIRST(
            MAP(func)(FILTER(lambda x: x is not None)((box(),)))
        )
    )


safe = lambda func: lambda value: OptionalBox.map(func)(OptionalBox.of(value))()
add_delivery = lambda cost: lambda total: total + cost
with_delivery = safe(add_delivery(DELIVERY_COST))


# Уровень 3
by_id = lambda orders: lambda order_id: FIRST(
    FILTER(lambda order: order["id"] == order_id)(orders)
)

order_box = lambda orders: lambda order_id: OptionalBox.map(by_id(orders))(
    OptionalBox.of(order_id)
)

map_order = lambda func: lambda orders: lambda order_id: OptionalBox.map(func)(
    order_box(orders)(order_id)
)()

find_order = map_order(IDENTITY)
order_total = map_order(get_total)


print("Уровень 1. Суммы заказов:", totals(ORDERS))
print("Уровень 2. С доставкой:", with_delivery(1200))
print("Уровень 3. Заказ №2:", find_order(ORDERS)(2))
print("Уровень 3. Сумма заказа №99:", order_total(ORDERS)(99))

