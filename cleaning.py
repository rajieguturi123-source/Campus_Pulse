import pandas as pd
import logging


def clean_sales_data(sales):
    """Clean and validate sales records."""

    print("\nCleaning sales data...")

    # Remove duplicate transaction IDs
    sales = sales.drop_duplicates(
        subset="transaction_id",
        keep="first"
    )

    # Remove records with missing important values
    sales = sales.dropna(
        subset=["item", "quantity", "unit_price"]
    )

    # Remove negative or zero quantities
    sales = sales[sales["quantity"] > 0]

    # Convert order date into datetime format
    sales["order_date"] = pd.to_datetime(
        sales["order_date"]
    )

    logging.info("Sales data cleaned successfully")

    return sales


def clean_feedback_data(feedback):
    """Clean and validate feedback records."""

    print("\nCleaning feedback data...")

    # Remove duplicate feedback IDs
    feedback = feedback.drop_duplicates(
        subset="feedback_id"
    )

    # Remove missing ratings
    feedback = feedback.dropna(
        subset=["rating"]
    )

    # Keep ratings between 1 and 5
    feedback = feedback[
        feedback["rating"].between(1, 5)
    ]

    # Remove negative waiting times
    feedback = feedback[
        feedback["wait_minutes"] >= 0
    ]

    logging.info("Feedback data cleaned successfully")

    return feedback