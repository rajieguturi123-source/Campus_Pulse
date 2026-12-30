import pandas as pd
import numpy as np


def analyze_sales(sales):
    """Calculate sales and revenue metrics."""

    # Calculate revenue for each transaction
    sales["revenue"] = (
        sales["quantity"] * sales["unit_price"]
    )

    # Total revenue
    total_revenue = np.sum(sales["revenue"])

    # Total units sold
    total_units = np.sum(sales["quantity"])

    # Sales by food item
    item_sales = sales.groupby("item")["quantity"].sum()

    # Best-selling item
    best_item = item_sales.idxmax()

    # Slowest-selling item
    slow_item = item_sales.idxmin()

    # Calculate food waste
    total_prepared = np.sum(sales["prepared_quantity"])
    total_sold = np.sum(sales["sold_quantity"])
    total_waste = total_prepared - total_sold

    return {
        "total_revenue": total_revenue,
        "total_units": total_units,
        "best_item": best_item,
        "slow_item": slow_item,
        "total_waste": total_waste,
        "item_sales": item_sales
    }


def analyze_feedback(feedback):
    """Calculate customer feedback metrics."""

    average_rating = np.mean(feedback["rating"])

    average_wait = np.mean(feedback["wait_minutes"])

    return {
        "average_rating": average_rating,
        "average_wait": average_wait
    }