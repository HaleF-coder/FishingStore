# Fishing Store Inventory Manager

## Business Problem

A small fishing store often runs out of popular fishing products during busy periods. The manager needs a simple way to track inventory and determine when products should be restocked.

## Business Question

What reorder level should the store use to reduce how often popular fishing products run out of stock?

## How to Run

### Requirements
- Python 3 installed
- Git installed

### Installation

1. Open the GitHub repository.
2. Click the green **Code** button, select **HTTPS**, and copy the repository URL.
3. Open PowerShell or a terminal.
4. Navigate to the folder where you want to save the project.
5. Clone the repository using `git clone https://github.com/HaleF-coder/FishingStore`.
6. Navigate into the cloned project folder using `cd FishingStore`.
7. Install Matplotlib using `py -m pip install matplotlib`.

### Running the Application

8. Start the program by running `py main.py` in the terminal.
9. The main menu will appear with seven options:
   1. View inventory
   2. Add or restock an item
   3. Record a sale
   4. Show low-stock alerts
   5. Sales report with charts
   6. Run 30-day simulation
   7. Save and exit
10. Enter the number of the option you want to use and follow the prompts.
11. Choose option 7 when finished. The program will save inventory and sales data to the CSV files before exiting.

## Menu Options

1. View inventory
2. Add or restock an item
3. Record a sale
4. Show low-stock alerts
5. Sales report with charts
6. Run 30-day simulation
7. Save and exit

## Project Files

- `main.py` - Runs the main menu and connects the program modules.
- `inventory.py` - Loads, saves, displays, and updates inventory and sales transactions.
- `reports.py` - Generates the sales report and creates sales charts.
- `simulation.py` - Runs inventory simulations and compares different reorder levels.
- `inventory.csv` - Stores inventory data.
- `sales.csv` - Stores sales transactions.
- `product_sales.png` - Bar chart showing units sold by product.
- `daily_revenue.png` - Line chart showing daily sales revenue.
- `simulation_results.png` - Bar chart comparing average stockout days for different reorder levels.
- `.gitignore` - Prevents unnecessary files from being included in the GitHub repository.

## Sales Charts

### Product Sales

![Product Sales](product_sales.png)

This chart compares the number of units sold for each fishing product.

### Daily Revenue

![Daily Revenue](daily_revenue.png)

This chart shows how the store's sales revenue changes over time.

## Inventory Simulation

### Business Question

What reorder level should the store use to reduce how often popular fishing products run out of stock?

### Simulation Setup

The simulation models one popular fishing product over a 30-day period. It uses random daily customer demand to represent changes in how many units customers purchase.

The simulation uses the following assumptions:

- Starting inventory: 20 units
- Daily customer demand: Randomly between 1 and 6 units
- Restock order quantity: 20 units
- Delivery time: 3 days
- Simulation period: 30 days
- Number of trials: 1,000 for each reorder level
- Reorder levels tested: 5, 10, 15, and 20, and 25 units

### Measurement

The simulation measures the average number of days per 30-day period when the store cannot meet customer demand because it does not have enough inventory.

The business goal is to average fewer than one out-of-stock day per month.

### Simulation Results

One simulation run produced the following results:

| Reorder Level | Average Out-of-Stock Days |
|---:|---:|
| 5 | 5.29 |
| 10 | 1.31 |
| 15 | 0.03 |
| 20 | 0.00 |
| 25 | 0.00 |

### Simulation Chart

![Simulation Results](simulation_results.png)

This chart compares the average number of out-of-stock days for each reorder level across 1,000 trials.

### Recommendation

Based on these results, the recommended reorder level is **15 units**. This is the lowest reorder level tested that meets the business goal of averaging fewer than one out-of-stock day per month.

Increasing the reorder level to 20 or 25 units produced no meaningful improvement in stockouts during this run. Using a reorder level of 15 may help the store avoid unnecessary inventory while still reducing the chance of running out of popular products.

### Assumptions and Limitations

The simulation assumes daily customer demand is randomly distributed between 1 and 6 units, restock orders always contain 20 units, and deliveries always take 3 days. Actual customer demand and delivery times may vary. The simulation measures stockouts but does not calculate ordering costs or inventory storage costs, so the recommendation focuses on product availability rather than total business costs.

## Author

Hale Farniok