import random
import matplotlib.pyplot as plt

# Starting inventory for the popular fishing product.
STARTING_INVENTORY = 20

# Minimum and maximum number of units customers may buy each day.
MIN_DAILY_DEMAND = 1
MAX_DAILY_DEMAND = 6

# Number of units added when a restock order arrives.
ORDER_QUANTITY = 20

# Number of days it takes for a restock order to arrive.
DELIVERY_DAYS = 3

# Number of days included in each simulation.
DAYS_IN_PERIOD = 30

# Number of times each reorder level will be tested.
TRIALS = 1000

# Reorder levels that will be compared.
REORDER_LEVELS = [5, 10, 15, 20, 25]

# Maximum acceptable average out-of-stock days per month.
MAX_ACCEPTABLE_STOCKOUT_DAYS = 1


# This function simulates one 30-day period for a fishing product.
def simulate_month(reorder_level):
    quantity = STARTING_INVENTORY
    stockout_days = 0
    delivery_day = 0

    for day in range(1, DAYS_IN_PERIOD + 1):

        # Add inventory if a restock order arrives.
        if delivery_day == day:
            quantity = quantity + ORDER_QUANTITY
            delivery_day = 0

        # Generate random customer demand for the day.
        demand = random.randint(MIN_DAILY_DEMAND, MAX_DAILY_DEMAND)

        # Record a stockout if inventory cannot meet customer demand.
        if demand > quantity:
            stockout_days = stockout_days + 1
            quantity = 0
        else:
            quantity = quantity - demand

         # Place a restock order if inventory reaches the reorder level.
        if quantity <= reorder_level and delivery_day == 0:
            delivery_day = day + DELIVERY_DAYS

    return stockout_days

# This function calculates the average stockout days across multiple simulations.
def calculate_average(reorder_level):
    total_stockout_days = 0

    for trial in range(TRIALS):
        total_stockout_days = total_stockout_days + simulate_month(reorder_level)

    average = total_stockout_days / TRIALS

    return average


# This function compares the average stockout days for each reorder level.
def run_simulation():
    results = {}

    print("\n===== FISHING STORE SIMULATION RESULTS =====")
    print("Reorder Level | Average Stockout Days")

    for level in REORDER_LEVELS:
        average = calculate_average(level)
        results[level] = average

        print(level, " | ", round(average, 2))

    # Find the lowest reorder level that meets the business goal.
    recommended_level = 0

    for level in REORDER_LEVELS:
        if results[level] < MAX_ACCEPTABLE_STOCKOUT_DAYS and recommended_level == 0:
            recommended_level = level

    print("\n===== RECOMMENDATION =====")

    if recommended_level > 0:
        print("Recommended reorder level:", recommended_level)
        print("This level averages fewer than 1 stockout day per month.")
    else:
        print("None of the tested reorder levels met the business goal.")
        print("Consider testing higher reorder levels.")

    # Create a bar chart comparing average stockout days.
    levels = list(results.keys())
    averages = list(results.values())

    plt.figure()
    plt.bar(levels, averages)
    plt.title("Average Stockout Days by Reorder Level")
    plt.xlabel("Reorder Level (Units)")
    plt.ylabel("Average Stockout Days per 30 Days")
    plt.tight_layout()
    plt.savefig("simulation_results.png")
    plt.show()

    print("Simulation chart saved successfully.")
    

