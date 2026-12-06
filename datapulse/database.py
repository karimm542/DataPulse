import os
from pathlib import Path
from dotenv import load_dotenv
import psycopg
from psycopg.rows import dict_row

env_path = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=env_path)
def connect_to_database():
    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        row_factory=dict_row
    )

    return connection
def get_transactions():
    with connect_to_database() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM transactions")
            transactions = cursor.fetchall()

    return transactions
def get_revenue_by_category():
    with connect_to_database() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT category, SUM(amount) AS total_revenue
                FROM transactions
                GROUP BY category
                ORDER BY total_revenue DESC
            """)

            return cursor.fetchall()