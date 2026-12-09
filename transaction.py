from datetime import datetime
from uuid import uuid4


class Transaction:
    def __init__(self, sku, quantity):
        self.sku = sku
        self.quantity = quantity

        self.transaction_id = str(uuid4())
        self.timestamp = datetime.now().isoformat()

    def describe(self):
        return f"{self.sku}: {self.quantity} units"


class Sale(Transaction):
    def __init__(self, sku, quantity, price):
        super().__init__(sku, quantity)
        self.price = price

    def revenue(self):
        return self.quantity * self.price

    def describe(self):
        return f"Sale: {self.sku}, {self.quantity} units"


class Restock(Transaction):
    def __init__(self, sku, quantity):
        super().__init__(sku, quantity)

    def describe(self):
        return f"Restock: {self.sku}, {self.quantity} units"


if __name__ == "__main__":
    sale = Sale("B100", 5, 30)
    restock = Restock("B100", 10)
    transactions = [sale, restock]
    print("Transaction History:")
    for transaction in transactions:
        print(transaction.describe())