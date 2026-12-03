# DataPulse — Transaction Analytics

## Project Overview

DataPulse is a Python-based transaction analytics project that processes sales data, validates transaction records, calculates key revenue metrics, and generates automated analytics reports.

The project demonstrates practical skills in Python programming, data processing, validation, and reporting.

## Key Features

- **CSV Data Processing:** Load transaction records from CSV files.
- **Data Validation:** Detect missing fields, invalid amounts, and non-positive transactions.
- **Error Handling:** Identify invalid records and record rejection reasons.
- **Revenue Analytics:** Calculate total and average transaction revenue.
- **Category Analysis:** Calculate revenue by category and identify the highest-performing category.
- **Automated Reporting:** Generate structured analytics reports in text format.

## Technologies Used

- Python
- CSV data processing
- File handling
- Exception handling
- Modular programming
- Git and GitHub

## Example Analytics Results

Based on the sample dataset:

| Metric | Result |
|---|---:|
| Total Revenue | 1,051.00 |
| Transactions Processed | 10 |
| Average Transaction | 105.10 |
| Top Performing Category | Electronics |
| Electronics Revenue | 735.50 |

## Project Structure

```text
DataPulse/
├── datapulse/
│   ├── data/
│   │   └── transactions.csv
│   ├── output/
│   │   └── analytics_report.txt
│   ├── analytics.py
│   ├── data_loader.py
│   ├── main.py
│   └── reports.py
├── .gitignore
└── README.md
```

## What I Learned

Through building DataPulse, I developed practical experience with:

- Writing modular Python applications
- Processing structured CSV data
- Validating data and handling exceptions
- Working with dictionaries, lists, and functions
- Calculating business-oriented analytics metrics
- Generating automated reports
- Using Git and GitHub for version control

