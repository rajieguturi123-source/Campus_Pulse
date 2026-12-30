
from utils import setup_logging
import logging

from visuals import create_sales_charts
from file_loader import load_all_data
from cleaning import clean_sales_data, clean_feedback_data
from database import create_database, save_data
from analysis import analyze_sales, analyze_feedback


# Step 0: Setup logging
setup_logging()

# Step 1: Load data
sales, feedback, menu = load_all_data()

# Step 2: Clean data
clean_sales = clean_sales_data(sales)
clean_feedback = clean_feedback_data(feedback)

# Step 3: Store data
connection = create_database()
save_data(connection, clean_sales, clean_feedback)
connection.close()

# Step 4: Analyze data
sales_results = analyze_sales(clean_sales)
feedback_results = analyze_feedback(clean_feedback)

# Step 5: Display results
print("\n========== CAMPUS PULSE ANALYSIS ==========")

print("\nTotal Revenue: Rs.", sales_results["total_revenue"])
print("Total Units Sold:", sales_results["total_units"])

print("Best Selling Item:", sales_results["best_item"])
print("Slowest Selling Item:", sales_results["slow_item"])

print("Total Food Waste:", sales_results["total_waste"])

print("\nSales by Food Item:")
print(sales_results["item_sales"])

print("\nAverage Customer Rating:",
      round(feedback_results["average_rating"], 2))

print("Average Waiting Time:",
      round(feedback_results["average_wait"], 2), "minutes")

# Step 6: Create charts
create_sales_charts(clean_sales)

logging.info("Campus Pulse project completed successfully")

print("\n========== CAMPUS PULSE PROJECT COMPLETED ==========")
