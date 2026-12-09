from inventory import record_sale, update_product, restock_product, add_product, find_product, deactivate_product


products = {
"001": {
"name": "Shirt",
"category": "Clothing",
"price": 20.00,
"quantity": 10,
"active": True
}
}

assert record_sale(products, "001", 2) == True
assert products["001"]["quantity"] == 8

assert record_sale(products, "001", 20) == False

assert update_product(products, "001", "New Shirt", 25.00) == True

assert products["001"]["price"] == 25.00

assert record_sale(products, "001", -1) == False
assert record_sale(products, "001", 0) == False
assert record_sale(products, "999", 1) == False
assert update_product(products, "001", "", 25.00) == False
assert update_product(products, "001", "Shirt", -5) == False

assert restock_product(products, "001", 5) == True
assert products["001"]["quantity"] == 13
assert restock_product(products, "001", -5) == False
assert restock_product(products, "001", 0) == False
assert restock_product(products, "999", 5) == False

new_product = {
"sku": "002",
"name": "Shoes",
"category": "Footwear",
"price": 60.00,
"quantity": 10,
"active": True
}

assert add_product(products, new_product) == True
assert add_product(products, new_product) == False
assert find_product(products, "002") == new_product
assert find_product(products, "999") is None
assert add_product(products, {"sku": ""}) == False

assert deactivate_product(products, "002") == True
assert products["002"]["active"] == False
assert deactivate_product(products, "002") == False
assert deactivate_product(products, "999") == False
assert record_sale(products, "002", 1) == False
assert restock_product(products, "002", 5) == False

from inventory import total_quantity

assert total_quantity([]) == 0
assert total_quantity([{"quantity": 10}, {"quantity": 5}]) == 15

from products import Product, SportsProduct

item = Product("P001", "Shoes", "Footwear", 75, 10)
ball = SportsProduct("B100", "Basketball", 30, 25)

assert item.inventory_value() == 750
assert ball.inventory_value() == 750
assert ball.category == "Sports"
assert isinstance(ball, Product)

print("All 32 tests passed!")



















