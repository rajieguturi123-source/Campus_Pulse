import matplotlib.pyplot as plt
from pathlib import Path


def create_sales_charts(sales):
    """Create and save Campus Pulse charts."""

    output_folder = Path("output")
    output_folder.mkdir(exist_ok=True)

    # Chart 1: Top 5 best-selling items
    item_sales = (
        sales.groupby("item")["quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    plt.figure(figsize=(9, 5))
    item_sales.plot(kind="bar")

    plt.title("Top 5 Best-Selling Canteen Items")
    plt.xlabel("Food Item")
    plt.ylabel("Units Sold")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(output_folder / "top_5_items.png")
    plt.close()

    # Chart 2: Daily revenue trend
    sales["revenue"] = sales["quantity"] * sales["unit_price"]

    daily_revenue = (
        sales.groupby("order_date")["revenue"]
        .sum()
    )

    plt.figure(figsize=(9, 5))
    daily_revenue.plot(kind="line", marker="o")

    plt.title("Daily Canteen Revenue Trend")
    plt.xlabel("Date")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(output_folder / "daily_revenue.png")
    plt.close()

    print("\nCharts created successfully!")