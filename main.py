import json
from inventory import search_by_name
from inventory import find_product, add_product
from inventory import restock_product, record_sale, inventory_report
from inventory import update_product, deactivate_product
from transaction import Sale, Restock
def recursive_total(sales):
    # Base case: no sales left
    if not sales:
        return 0
    # Recursive case: add remaining quantities
    return sales[0]["quantity"] + recursive_total(sales[1:])
def display_menu():
    print("\nInventory and Sales Tracker")
    print("1. Add product")
    print("2. Search product")
    print("3. Update product")
    print("4. Deactivate product")
    print("5. Restock product")
    print("6. Record sale")
    print("7. View inventory report")
    print("8. View low-stock report")
    print("9. View sales report")
    print("10. Save data")
    print("11. Load data")
    print("12. Exit")

def main():
    sales = []
    transactions = []
    products = {}

    try:
        with open("inventory.json", "r") as file:
            data = json.load(file)
        saved_products = data["products"]
        saved_sales = data["sales"]
        if not isinstance(saved_products, dict) or not isinstance(saved_sales, list):
            raise ValueError("Invalid saved data")
        products = saved_products
        sales = saved_sales
        print("Saved data loaded successfully.")
    except FileNotFoundError:
        print("Starting with empty inventory.")
    except (ValueError, KeyError, TypeError):
        print("Invalid saved data.")
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            try:
                product = {
                    "sku": input("Enter SKU: "),
                    "name": input("Enter name: "),
                    "category": input("Enter category: "),
                    "price": float(input("Enter price: ")),
                    "quantity": int(input("Enter quantity: ")),
                    "low_stock_threshold": int(input("Enter threshold: ")),
                    "active": True
                    }

                if add_product(products, product):
                    print("Product added successfully.")
                else:
                    print("Unable to add product.")
            except ValueError:
                print("Invalid number entered.")
        elif choice == "2":
            search = input("Enter SKU or product name: ")
            product = find_product(products, search)
            if product is not None:
                print(product)
            else:
                results = search_by_name(products, search)
                if results:
                    for product in results:
                        print(product)
                else:
                    print("Product not found.")
        elif choice == "3":
            sku = input("Enter SKU: ")
            name = input("Enter new name: ")
            try:
                price = float(input("Enter new price: "))
                if update_product(products, sku, name, price):
                    print("Product updated successfully.")
                else:
                    print("Unable to update product.")
            except ValueError:
                print("Invalid price.")
        elif choice == "4":
            sku = input("Enter SKU: ")
            if deactivate_product(products, sku):
                print("Product deactivated successfully.")
            else:
                print("Unable to deactivate product.")
        elif choice == "5":
            sku = input("Enter SKU: ")
            try:
                quantity = int(input("Enter quantity: "))
                if restock_product(products, sku, quantity):
                    transactions.append(Restock(sku, quantity))
                    print("Product restocked successfully.")

                else:
                    print("Unable to restock product.")
            except ValueError:
                print("Invalid quantity entered.")
        elif choice == "6":
            sku = input("Enter SKU: ")
            try:
                quantity = int(input("Enter quantity: "))
                if record_sale(products, sku, quantity):
                    product = find_product(products, sku)
                    revenue = product["price"] * quantity
                    sales.append({"sku": sku, "quantity": quantity, "revenue": revenue})
                    transactions.append(Sale(sku, quantity, product["price"]))
                    print("Sale recorded successfully.")

                else:
                    print("Unable to record sale.")
            except ValueError:
                print("Invalid quantity entered.")

        elif choice == "7":
                inventory_report(products)

        elif choice == "8":
            for product in products.values():
                if product["active"] and product["quantity"] <= product["low_stock_threshold"]:
                    print(product["name"], product["quantity"])

        elif choice == "9":
            print("Transaction History (Current Session):")
            for transaction in transactions:
                print(transaction.describe())
            total_revenue = 0
            product_sales = {}
            category_sales = {}

            for sale in sales:
                print(sale)
                sku = sale["sku"]
                revenue = sale["revenue"]
                total_revenue += revenue

                product_sales[sku] = product_sales.get(sku, 0) + sale["quantity"]

                product = products.get(sku, {})
                category = product.get("category", "Unknown")
                category_sales[category] = category_sales.get(category, 0) + revenue

            print(f"Total revenue: ${total_revenue:.2f}")
            print("Total units sold:", sum(product_sales.values()))
            print("Recursive total:", recursive_total(sales))
            if product_sales:
                best = max(product_sales, key=product_sales.get)
                print("Best-selling product:", best)

            for sku, quantity in product_sales.items():
                print(sku, quantity)

            for category, revenue in category_sales.items():
                print(f"{category}: ${revenue:.2f}")
        elif choice =="10":
            with open("inventory.json", "w") as file:
                json.dump({"products": products, "sales": sales}, file, indent=4)
            print("Data saved successfully.")
        elif choice == "11":
            try:
                with open("inventory.json", "r") as file:
                    data = json.load(file)
                saved_products = data["products"]
                saved_sales = data["sales"]
                if not isinstance(saved_products, dict) or not isinstance(saved_sales, list):
                    raise ValueError("Invalid saved data")
                products = saved_products
                sales = saved_sales
                print("Data loaded successfully.")
            except FileNotFoundError:
                print("No saved data found.")
            except (ValueError, KeyError, TypeError):
                print("Invalid saved data.")
        elif choice == "12":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()


