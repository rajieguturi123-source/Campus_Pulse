import sqlite3
import logging


def create_database():
    """Create SQLite database and tables."""

    connection = sqlite3.connect("campus_pulse.db")

    cursor = connection.cursor()

    # Create sales table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            transaction_id INTEGER PRIMARY KEY,
            order_date TEXT,
            order_time TEXT,
            item TEXT,
            category TEXT,
            quantity INTEGER,
            unit_price REAL,
            sold_quantity INTEGER,
            prepared_quantity INTEGER,
            time_slot TEXT
        )
    """)

    # Create feedback table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            feedback_id TEXT PRIMARY KEY,
            order_date TEXT,
            item TEXT,
            rating INTEGER,
            wait_minutes INTEGER,
            comment TEXT
        )
    """)

    connection.commit()

    logging.info("Database and tables created successfully")

    return connection


def save_data(connection, sales, feedback):
    """Save cleaned data into SQLite database."""

    sales.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    feedback.to_sql(
        "feedback",
        connection,
        if_exists="replace",
        index=False
    )

    print("Sales and feedback data saved successfully!")

    connection.commit()