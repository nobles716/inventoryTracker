# Inventory and Sales Tracker

Author: Prodigy Nobles
Course: COSC 240
## Week 1 - Project Introduction and Planning

The purpose of this project is to develop
an inventory and sales tracker using Python.

I selected a sporting goods store as my
business scenario and identified the main
features needed to manage products,
inventory, and sales.
## Week 2 - Project Charter and Calculation Prototype

I created a project charter for a sporting goods
store and developed a Python prototype to
calculate product subtotals.

The GitHub repository includes a README,
.gitignore, and prototype.py.

## Week 3 - Product Data and State Trace

I organized product information using SKUs,
product names, categories, prices, quantities,
low-stock thresholds, and active status.

I created a state trace to demonstrate how
inventory quantities change after restocking
and recording sales.

The expected inventory and sales receipt
outputs are documented in the README.


### Store Scenario

For my project, I decided to create an
inventory and sales tracker for a small
sporting goods store. The store sells
running shoes, athletic clothing, and
workout equipment. This program will
help the store keep track of its products
and sales while staying organized.

### Project Purpose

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

## Development Progress After Week 5

### Core Program Development
The program allows users to add, search,
update, deactivate, and restock products.
It also records sales and prevents overselling.

### Data Storage
JSON files are used to save and load
inventory and sales information.

## Week 6 - Menu Loops and Functions

I created a repeating menu with separate functions for adding products, searching, restocking, and recording sales.

## Week 7 - String Handling and Checkpoint 1

I worked on product searches, readable menu options, SKU handling, and formatting prices to two decimal places.

## Week 8 - Lists and Dictionaries

Products are stored in a dictionary using SKUs. Sales are stored in a list. The program supports product updates, inventory reports, low-stock reports, and sales reports.

## Week 9 - Product Class

I created a Product class and a SportsProduct subclass to organize product information and calculate inventory value.

## Week 10 - Exceptions and Test Suite

I tested valid sales, invalid quantities, duplicate SKUs, missing products, inactive products, and overselling. A rejected oversell left inventory and sales totals unchanged during manual testing.

## Week 11 - Modules and Integration Checkpoint

I separated the program into main.py, inventory.py, products.py, validation.py, transaction.py, and test_inventory.py. Each file has a different responsibility.

## Week 12 - Persistent JSON Data

The program uses inventory.json to save and load inventory and sales information. I tested saving data, exiting the program, and restarting it to confirm that inventory quantities were preserved.
## Week 13 - Inheritance

The Transaction class is the parent class
of the Sale and Restock classes.
Each subclass has its own description
of the transaction.

## Week 14 - Recursion

A recursive function calculates the total
number of units sold. The recursive result
matched the regular sales report.

## Week 15 - Final Testing and Reports

The program generates inventory, low-stock,
sales, revenue, and best-selling product reports.

Testing included valid sales, overselling,
duplicate SKUs, invalid quantities, and
inactive products.

## Week 16 - Final Delivery

The Python source files and README have
been uploaded to a public GitHub repository.

### How to Run the Program

Open the project folder and run:

python main.py

### How to Run the Tests

python test_inventory.py

### Individual Reflection

This project helped me understand Python
functions, classes, inheritance, recursion,
validation, and JSON storage.

One of my biggest challenges was fixing
errors and connecting multiple Python files.
Testing helped me improve the program
and identify mistakes.
