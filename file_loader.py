import pandas as pd
import json
import logging
from pathlib import Path

# Project data folder
DATA_FOLDER = Path("data")


def load_sales():
    """Load sales data from CSV."""
    file_path = DATA_FOLDER / "sales.csv"
    return pd.read_csv(file_path)


def load_feedback():
    """Load feedback data from CSV."""
    file_path = DATA_FOLDER / "feedback.csv"
    return pd.read_csv(file_path)


def load_menu():
    """Load menu data from JSON."""
    file_path = DATA_FOLDER / "menu.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_all_data():
    """Load all Campus Pulse input files."""
    try:
        sales = load_sales()
        feedback = load_feedback()
        menu = load_menu()

        logging.info("All input files loaded successfully")

        return sales, feedback, menu

    except FileNotFoundError as error:
        logging.error(f"Input file not found: {error}")
        raise

    except Exception as error:
        logging.error(f"Error loading data: {error}")
        raise