from transaction import Sale, Restock

def find_product(products, sku):
                return products.get(sku.strip().upper())


def add_product(products, product):
                sku = product["sku"].strip().upper()

                if sku == "" or sku in products:
                                return False

                product["sku"] = sku
                products[sku] = product
                return True

def restock_product(products, sku, quantity):
                product = find_product(products, sku)

                if product is None or not product["active"]:
                                return False

                if type(quantity) is not int or quantity <= 0:
                                return False

                transaction = Restock(sku, quantity)
                product["quantity"] += transaction.quantity
                return True

def record_sale(products, sku, quantity):
                product = find_product(products, sku)

                if product is None or not product["active"]:
                                return False

                if type(quantity) is not int or quantity <= 0:
                                return False

                if quantity > product["quantity"]:
                                return False

                transaction = Sale(sku, quantity, product["price"])
                product["quantity"] -= transaction.quantity
                return True

def inventory_report(products):
                if not products:
                                print("Inventory is empty.")
                                return

                for sku, product in products.items():
                                print("SKU:", sku)
                                print("Name:", product["name"])
                                print("Category:", product["category"])
                                print(f"Price: ${product['price']:.2f}")
                                print("Quantity:", product["quantity"])
                                print("Active:", product["active"])
                                print("--------------------")

def update_product(products, sku, name, price):
    product = find_product(products, sku)

    if product is None or not product["active"]:
        return False

    if not name.strip() or price < 0:
        return False

    product["name"] = name.strip()
    product["price"] = price
    return True

def deactivate_product(products, sku):
    product = find_product(products, sku)

    if product is None or not product["active"]:
        return False

    product["active"] = False
    return True

def search_by_name(products, search_text):
    search_text = search_text.strip().lower()
    results = []

    for product in products.values():
        if search_text in product["name"].lower():
                results.append(product)

    return results

def total_quantity(items):
    if not items:
        return 0
    return items[0]["quantity"] + total_quantity(items[1:])