# Sample products for the inventory tracker

products = [
{
"sku": "P001",
"name": "Running Shoes",
"category": "Footwear",
"unit_price": 75.00,
"quantity": 10,
"low_stock_threshold": 3,
"active": True
},
{
"sku": "P002",
"name": "Training Shirt",
"category": "Clothing",
"unit_price": 25.00,
"quantity": 15,
"low_stock_threshold": 5,
"active": True
},
{
"sku": "P003",
"name": "Water Bottle",
"category": "Accessories",
"unit_price": 12.00,
"quantity": 8,
"low_stock_threshold": 3,
"active": True
}
]

class Product:
    def __init__(self, sku, name, category, price, quantity):
        self.sku = sku
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def inventory_value(self):
        return self.price * self.quantity


class SportsProduct(Product):
    def __init__(self, sku, name, price, quantity):
        super().__init__(sku, name, "Sports", price, quantity)