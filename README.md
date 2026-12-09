# Inventory and Sales Tracker

Author: Prodigy Nobles
Course: COSC 240

## Project Charter

### Store Scenario

For my project, I decided to create an
inventory and sales tracker for a small
sporting goods store. The store sells
running shoes, athletic clothing, and
workout equipment. This program will
help the store keep track of its products
and sales while staying organized.

###Project Purpose

The goal is to help the store manage 
its inventory and track sales while
preventing mistakes like overselling 



### Individual Work Plan

I will work on this project by myself.
I plan to build the program one step at
a time and test each part as I go.
I will also fix any errors before
submitting my final project.

### Expected Menu Actions

- Add new products
- Search for products
- Update product information
- Deactivate products
- Restock products
- Record sales
- View inventory
- View low-stock products
- View sales and revenue reports
- View best-selling products
- Save and load data
- Exit the program

### Definition of Done

My project will be complete when all the
required features work properly. I will
make sure the program handles incorrect
inputs, saves and loads data, and passes
all required tests before I submit it.## Week 3 - Product Data and State Trace

### Product Fields

- SKU
- Name
- Category
- Unit price
- Quantity
- Low-stock threshold
- Active status

### Sample Products

- Running Shoes
- Training Shirt
- Water Bottle

### State Trace

Product: Training Shirt
Starting quantity: 15
Restock quantity: 5
Quantity after restock: 20
Items sold: 3
Unit price: $25.00
Subtotal: $75.00
Remaining quantity: 17

### Expected Output

Inventory line:
P002 | Training Shirt | $25.00 | Qty: 17

Sales receipt line:
P002 | Training Shirt | 3 x $25.00 = $75.00



## Week 4 - Input Validation

### Validation Rules

- Prices must be greater than zero.
- Prices must be finite numbers.
- Inventory quantities cannot be negative.
- Quantities must be whole numbers.
- Sales quantities must be greater than zero.
- Sales cannot exceed available inventory.

### Test Results

All 16 validation checks passed.
The program accepted valid inputs and
rejected invalid prices, negative quantities,
decimal quantities, and overselling in the
test cases.

### Additional Validation Tests

- Duplicate SKU was rejected.
- Blank product name was rejected.
- Blank SKU was rejected.
- An oversell attempt of 50 items was rejected.
- Inventory remained at 17 after the rejected actions.

The prototype successfully rejected the invalid
inputs tested without changing the inventory quantity.

## Week 5 - Workflow Decomposition

### Add Product Pseudocode

1. Ask the user for product information.
2. Check that the SKU is not already used.
3. Validate the name, category, price,
quantity, and low-stock threshold.
4. If the information is invalid, reject it.
5. If valid, add the product to inventory.
6. Display a confirmation message.

### Restock Pseudocode

1. Ask the user for the product SKU.
2. Search for the product in inventory.
3. Reject the request if the product
does not exist or is inactive.
4. Ask how many items to restock.
5. Validate that the quantity is a positive
whole number.
6. Add the quantity to the current inventory.
7. Display the updated quantity.

### Record Sale Pseudocode

1. Ask the user for the product SKU.
2. Find the product in inventory.
3. Reject the sale if the product does
not exist or is inactive.
4. Ask how many items the customer wants.
5. Validate the requested quantity.
6. Reject the sale if inventory is insufficient.
7. Calculate the total sales price.
8. Subtract the sold quantity from inventory.
9. Record the transaction.
10. Display the sales receipt.

### Inventory Report Pseudocode

1. Retrieve all products from inventory.
2. Check if the inventory is empty.
3. If empty, display a message.
4. Loop through each product.
5. Display the SKU, name, category,
price, quantity, and active status.
6. Display prices with two decimal places.
7. Return to the main menu.

### Function and Testing Order

1. valid_text() - Check for blank inputs.
2. valid_sku() - Check for duplicate SKUs.
3. valid_price() - Validate product prices.
4. valid_quantity() - Validate quantities.
5. valid_sale() - Prevent overselling.
6. find_product() - Find a product by SKU.
7. add_product() - Add a new product.
8. restock_product() - Increase inventory.
9. record_sale() - Process a sale.
10. inventory_report() - Display inventory.
11. display_menu() - Show menu options.
12. main() - Run the program.

I will test each function before moving
to the next one. This will help me find
and fix errors before combining everything.

### Menu Mock-up

Inventory and Sales Tracker

1. Add product
2. Search product
3. Update product
4. Deactivate product
5. Restock product
6. Record sale
7. View inventory report
8. View low-stock report
9. View sales report
10. Save data
11. Load data
12. Exit

Enter your choice:

The menu will repeat until the user
chooses to exit the program.