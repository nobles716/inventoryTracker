import math


def valid_price(price):
    try:
        price = float(price)
        return math.isfinite(price) and price > 0
    except (ValueError, TypeError):
        return False


def valid_quantity(quantity):
    try:
        quantity = int(str(quantity))
        return quantity >= 0
    except (ValueError, TypeError):
        return False


def valid_sale(quantity, available):
    if not valid_quantity(quantity):
        return False
    if not valid_quantity(available):
        return False
    return 0 < int(quantity) <= int(available)


def valid_text(value):
    return isinstance(value, str) and bool(value.strip())


def valid_sku(sku, products):
    if not valid_text(sku):
        return False
    return sku.strip().upper() not in products



