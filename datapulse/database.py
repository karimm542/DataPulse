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
def get_customer_analysis():
    with connect_to_database() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    customer_id,
                    SUM(amount) AS total_spent,
                    COUNT(*) AS transaction_count,
                    ROUND(AVG(amount), 2) AS average_spent
                FROM transactions
                GROUP BY customer_id
                ORDER BY total_spent DESC
            """)
            return cursor.fetchall()
def save_products(products):
    with connect_to_database() as connection:
        with connection.cursor() as cursor:
            for product in products:
                cursor.execute(
                    """
                    INSERT INTO products (
                        product_id,
                        title,
                        price,
                        category,
                        description
                    )
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (product_id)
                    DO UPDATE SET
                        title = EXCLUDED.title,
                        price = EXCLUDED.price,
                        category = EXCLUDED.category,
                        description = EXCLUDED.description,
                        updated_at = CURRENT_TIMESTAMP
                    """,
                    (
                        product["id"],
                        product["title"],
                        product["price"],
                        product["category"],
                        product["description"]
                    )
                )