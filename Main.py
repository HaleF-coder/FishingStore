import csv
import matplotlib.pyplot as plt

# Stores the fishing products, prices, quantities, and reorder levels.
inventory = {}

# Stores all recorded fishing store sales.
sales = []

# This function loads inventory information from the CSV file.
def load_inventory():
    with open("inventory.csv", "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            item = row[0]

            inventory[item] = {
                "price": float(row[1]),
                "qty": int(row[2]),
                "reorder": int(row[3])
            }


# This function saves the current inventory to the CSV file.
def save_inventory():
    with open("inventory.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["item", "price", "qty", "reorder"])

        for item in inventory:
            writer.writerow([
                item,
                inventory[item]["price"],
                inventory[item]["qty"],
                inventory[item]["reorder"]
            ])

# This function loads previous sales from the CSV file.
def load_sales():
    with open("sales.csv", "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            sale = {
                "date": row[0],
                "item": row[1],
                "qty": int(row[2]),
                "total": float(row[3])
            }

            sales.append(sale)

# This function saves all recorded sales to the CSV file.
def save_sales():
    with open("sales.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["date", "item", "qty", "total"])

        for sale in sales:
            writer.writerow([
                sale["date"],
                sale["item"],
                sale["qty"],
                sale["total"]
            ])

# This function records a sale and updates inventory.
def record_sale():
    item = input("Enter the product sold: ").lower()

    if item in inventory:
        qty = input("Enter the quantity sold: ")

        if qty.isdigit():
            qty = int(qty)

            if qty > 0 and qty <= inventory[item]["qty"]:
                total = qty * inventory[item]["price"]

                inventory[item]["qty"] = inventory[item]["qty"] - qty

                sale = {
                    "date": input("Enter the sale date (YYYY-MM-DD): "),
                    "item": item,
                    "qty": qty,
                    "total": total
                }

                sales.append(sale)

                print("Sale recorded successfully.")
                print("Sale total: $", round(total, 2))

            else:
                print("Invalid quantity or not enough inventory.")

        else:
            print("Invalid quantity. Enter a whole number.")

    else:
        print("Product not found in inventory.")

# This function displays a summary of all recorded sales.
def sales_report():
    print("\n===== FISHING STORE SALES REPORT =====")

    if len(sales) == 0:
        print("No sales have been recorded yet.")

    else:
        total_revenue = 0
        total_units = 0
        product_sales = {}

        for sale in sales:
            total_revenue = total_revenue + sale["total"]
            total_units = total_units + sale["qty"]

            item = sale["item"]

            if item in product_sales:
                product_sales[item] = product_sales[item] + sale["qty"]
            else:
                product_sales[item] = sale["qty"]

        number_sales = len(sales)
        average_sale = total_revenue / number_sales

        best_seller = ""
        highest_sales = 0

        for item in product_sales:
            if product_sales[item] > highest_sales:
                highest_sales = product_sales[item]
                best_seller = item

        print("Number of Sales:", number_sales)
        print("Total Units Sold:", total_units)
        print("Total Revenue: $", round(total_revenue, 2))
        print("Average Sale: $", round(average_sale, 2))
        print("Best-Selling Product:", best_seller)

        print("\n===== SALES BY PRODUCT =====")

        for item in product_sales:
            print(item, ":", product_sales[item], "units sold")

# This function creates charts showing fishing store sales.
def sales_charts():
    if len(sales) == 0:
        print("No sales data available to create charts.")
        return

    product_sales = {}
    daily_revenue = {}

    for sale in sales:
        item = sale["item"]
        qty = sale["qty"]
        date = sale["date"]
        total = sale["total"]

        if item in product_sales:
            product_sales[item] = product_sales[item] + qty
        else:
            product_sales[item] = qty

        if date in daily_revenue:
            daily_revenue[date] = daily_revenue[date] + total
        else:
            daily_revenue[date] = total

    # Create a bar chart showing units sold by product.
    plt.figure()
    plt.bar(product_sales.keys(), product_sales.values())
    plt.title("Fishing Products Sold")
    plt.xlabel("Product")
    plt.ylabel("Units Sold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("product_sales.png")
    plt.show()

    # Create a line chart showing revenue by date.
    dates = sorted(daily_revenue.keys())
    revenue = []

    for date in dates:
        revenue.append(daily_revenue[date])

    plt.figure()
    plt.plot(dates, revenue, marker="o")
    plt.title("Daily Fishing Store Revenue")
    plt.xlabel("Date")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("daily_revenue.png")
    plt.show()

    print("Charts saved successfully.")

# This function displays the main menu options.
def show_menu():
    print("\n===== FISHING STORE INVENTORY MANAGER =====")
    print("1. View inventory")
    print("2. Add or restock an item")
    print("3. Record a sale")
    print("4. Show low-stock alerts")
    print("5. Sales report with charts")
    print("6. Run 30-day simulation")
    print("7. Save and exit")
    print("8. View sales report")
    print("9. View sales charts")

# This function displays every fishing product and its details.
def view_inventory():
    print("\n===== CURRENT INVENTORY =====")

    for item in inventory:
        print("Product:", item)
        print("Price: $", inventory[item]["price"])
        print("Quantity:", inventory[item]["qty"])
        print("Reorder Level:", inventory[item]["reorder"])
        print("-----------------------------")

# This function adds a new product or updates an existing product.
def add_item():
    item = input("Enter the product name: ").lower()

    if item in inventory:
        print("Current quantity:", inventory[item]["qty"])
        amount = input("Enter the quantity to add: ")

        if amount.isdigit():
            inventory[item]["qty"] = inventory[item]["qty"] + int(amount)
            print("Inventory updated successfully.")
        else:
            print("Invalid quantity. Please enter a whole number.")

    else:
        price = input("Enter the product price: ")
        qty = input("Enter the starting quantity: ")
        reorder = input("Enter the reorder level: ")

        if price.replace(".", "", 1).isdigit() and qty.isdigit() and reorder.isdigit():
            inventory[item] = {
                "price": float(price),
                "qty": int(qty),
                "reorder": int(reorder)
            }
            print("New product added successfully.")
        else:
            print("Invalid information. Please enter valid numbers.")

# This function runs the main menu until the user chooses to exit.
def main():
    choice = ""

    while choice != "7":
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "7":
             save_inventory()
             save_sales()
             print("Saving data and exiting the program. Goodbye!")

        elif choice == "1":
            view_inventory()

        elif choice == "2":
            add_item()

        elif choice == "3":
            record_sale()

        elif choice == "4":
            print("Coming soon")

        elif choice == "5":
            print("Coming soon")

        elif choice == "6":
            print("Coming soon")

        elif choice == "8":
            sales_report()

        elif choice == "9":
            sales_charts()

        else:
            print("Invalid choice. Please select an option from 1 to 9.")


load_inventory()
load_sales()
main()
