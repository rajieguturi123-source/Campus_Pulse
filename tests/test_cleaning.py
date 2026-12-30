
import unittest
import pandas as pd

from cleaning import clean_sales_data, clean_feedback_data


class TestCampusPulse(unittest.TestCase):

    def test_duplicate_sales_removed(self):
        sales = pd.DataFrame({
            "transaction_id": [101, 101, 102],
            "item": ["Tea", "Tea", "Dosa"],
            "quantity": [10, 10, 5],
            "unit_price": [10, 10, 40],
            "order_date": [
                "2026-12-21",
                "2026-12-21",
                "2026-12-22"
            ]
        })

        result = clean_sales_data(sales)

        self.assertEqual(len(result), 2)

    def test_invalid_feedback_removed(self):
        feedback = pd.DataFrame({
            "feedback_id": ["F101", "F102", "F103"],
            "rating": [5, 6, 3],
            "wait_minutes": [5, 10, 15]
        })

        result = clean_feedback_data(feedback)

        self.assertEqual(len(result), 2)


if __name__ == "__main__":
    unittest.main()
