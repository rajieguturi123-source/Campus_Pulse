# Campus Pulse – Smart Canteen & Student Experience Analytics

## 1. Project Overview

Campus Pulse is a Python-based data engineering project designed to analyse college canteen sales and student feedback.

The project collects sales, feedback, and menu data, cleans and validates records, stores trusted data in an SQLite database, performs data analysis, and generates visual reports.

## 2. Project Objectives

- Analyse canteen sales and revenue.
- Identify best-selling and slow-moving food items.
- Detect duplicate and invalid records.
- Calculate food waste.
- Understand student satisfaction and waiting times.
- Generate charts to support better canteen management decisions.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data ingestion and cleaning |
| NumPy | Numerical calculations |
| SQLite | Database storage |
| Matplotlib | Data visualisation |
| JSON and CSV | Input data formats |
| Unittest | Automated testing |

## 4. Project Architecture

Input Files → Data Ingestion → Data Cleaning → SQLite Database → Data Analysis → Visualisation → Reports

## 5. Project Structure

```text
Campus_Pulse/
│
├── data/
│   ├── sales.csv
│   ├── feedback.csv
│   └── menu.json
│
├── output/
│   ├── top_5_items.png
│   └── daily_revenue.png
│
├── tests/
│   └── test_cleaning.py
│
├── logs/
│   └── campus_pulse.log
│
├── main.py
├── file_loader.py
├── cleaning.py
├── database.py
├── analysis.py
├── visuals.py
├── utils.py
├── campus_pulse.db
└── README.md
```

## 6. Data Processing

The project performs the following operations:

- Reads sales and feedback CSV files.
- Loads menu information from JSON.
- Removes duplicate transaction records.
- Handles missing item names.
- Removes negative quantities.
- Validates customer ratings between 1 and 5.
- Stores cleaned sales and feedback records in SQLite.

## 7. Analysis Metrics

- Total revenue
- Total units sold
- Best-selling item
- Slowest-selling item
- Total food waste
- Average customer rating
- Average waiting time

## 8. Visualisation

The project generates:

1. Top 5 Best-Selling Canteen Items – Bar chart.
2. Daily Canteen Revenue Trend – Line chart.

## 9. Reliability and Testing

- Logging records project execution details.
- Exception handling is included in the data ingestion module.
- Unit tests validate duplicate removal and invalid feedback removal.

## 10. How to Run the Project

1. Install Python.
2. Open the Campus_Pulse project folder.
3. Create and activate a virtual environment.
4. Install the required packages:

```bash
py -m pip install pandas numpy matplotlib
```

5. Run the project:

```bash
py main.py
```

6. Run automated tests:

```bash
py -m unittest discover -s tests -v
```

## 11. Conclusion

Campus Pulse demonstrates a complete beginner-level data engineering workflow using Python. It transforms raw canteen data into trusted, structured information and useful business insights.

The results can help canteen management improve food preparation, reduce waste, monitor sales, and enhance student satisfaction.

## 12. Future Enhancements

- Integrate real-time canteen sales APIs.
- Develop an interactive dashboard.
- Add automated daily reports.
- Predict food demand using machine learning.
- Provide recommendations to reduce food waste.