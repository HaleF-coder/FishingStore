import matplotlib.pyplot as plt
import inventory


# This function displays a summary of all recorded sales.
def sales_report():
    print("\n===== FISHING STORE SALES REPORT =====")

    if len(inventory.sales) == 0:
        print("No sales have been recorded yet.")

    else:
        total_revenue = 0
        total_units = 0
        product_sales = {}

        for sale in inventory.sales:
            total_revenue = total_revenue + sale["total"]
            total_units = total_units + sale["qty"]

            item = sale["item"]

            if item in product_sales:
                product_sales[item] = product_sales[item] + sale["qty"]
            else:
                product_sales[item] = sale["qty"]

        number_sales = len(inventory.sales)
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
    if len(inventory.sales) == 0:
        print("No sales data available to create charts.")
        return

    product_sales = {}
    daily_revenue = {}

    for sale in inventory.sales:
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
