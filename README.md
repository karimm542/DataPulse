# DataPulse – Transaction & Product Analytics

## About the Project

DataPulse is a project I started to improve my Python skills and get practical experience working with data.

The idea was to build a small analytics application that can process transaction data, calculate revenue metrics and work with a PostgreSQL database.

As the project developed, I also added an external API to retrieve product information and store it in the database.

I'm building DataPulse step by step and using it to learn more about Python, SQL, databases and APIs.

## What the Project Can Do

- Retrieve and validate transaction data from PostgreSQL.
- Calculate total revenue and average transaction value.
- Analyse revenue by category.
- Identify the best-performing category.
- Connect to a PostgreSQL database.
- Retrieve product information from an external REST API.
- Validate product data before saving it.
- Insert and update products in PostgreSQL.
- Generate analytics reports.
- Run automated tests using pytest.

## Technologies

- Python
- PostgreSQL
- SQL
- REST APIs
- Requests
- Psycopg
- Python-dotenv
- Pytest
- Git and GitHub

## Example Results

These results are based on the sample transaction data included in the project.

| Metric | Result |
|---|---:|
| Total Revenue | 1,051.00 |
| Number of Transactions | 10 |
| Average Transaction | 105.10 |
| Best Performing Category | Electronics |
| Electronics Revenue | 735.50 |
| Clothing Revenue | 195.00 |
| Food Revenue | 120.50 |

## Project Structure

```text
DataPulse/
├── datapulse/
│   ├── data/
│   │   └── transactions.csv
│   ├── output/
│   │   └── analytics_report.txt
│   ├── tests/
│   │   └── test_analytics.py
│   ├── main.py
│   ├── analytics.py
│   ├── data_loader.py
│   ├── database.py
│   ├── product_api.py
│   └── reports.py
├── .gitignore
├── requirements.txt
└── README.md
```

## What I've Learned

While working on DataPulse, I've gained practical experience with:

- Writing Python functions and organising code into modules.
- Working with lists and dictionaries.
- Reading, processing and validating data.
- Writing SQL queries and working with PostgreSQL.
- Connecting Python to external REST APIs.
- Handling errors and invalid data.
- Using Git and GitHub to manage my project.
- Writing basic automated tests with pytest.

## What's Next?

DataPulse is still a work in progress. I'd like to add more features as I continue learning, especially:

- More detailed customer and product analytics.
- Data visualisation.
- Interactive dashboards.
- Further improvements to the data processing pipeline.
