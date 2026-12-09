from products import products

product = products[1].copy()

print("Product:", product["name"])
print("Starting quantity:", product["quantity"])

# Restock 5 items
product["quantity"] += 5
print("After restock:", product["quantity"])

# Sell 3 items
sold = 3
subtotal = sold * product["unit_price"]
product["quantity"] -= sold

print("Items sold:", sold)
print(f"Subtotal: ${subtotal:.2f}")
print("Remaining quantity:", product["quantity"])

from validation import valid_sale

# Test an oversell attempt
before = product["quantity"]
attempted_sale = 50

if valid_sale(attempted_sale, before):
    product["quantity"] -= attempted_sale
else:
    print("Sale rejected: insufficient inventory")

print("Quantity before:", before)
print("Quantity after:", product["quantity"])
assert product["quantity"] == before

from validation import valid_text, valid_sku

inventory = {"P002": product}

# Test duplicate SKU and blank name
before = product["quantity"]

if not valid_sku("P002", inventory):
    print("Duplicate SKU rejected")

if not valid_text(""):
    print("Blank name rejected")

assert product["quantity"] == before
print("Quantity unchanged:", product["quantity"])