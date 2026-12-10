from reports import save_report
from customer_analytics import analyse_customers
from database import (
    get_transactions,
    get_revenue_by_category,
    save_products
)
from product_api import get_products, is_valid_product
from analytics import (
    calculate_total_revenue,
    calculate_average_transaction,
    is_valid_transaction
)
transactions = get_transactions()
from analytics import (
    calculate_total_revenue,
    calculate_average_transaction,
    is_valid_transaction,
    calculate_revenue_by_category,
)
valid_transactions = []
invalid_transactions = []
for transaction in transactions:
    is_valid, reason = is_valid_transaction(transaction)

    if is_valid:
        valid_transactions.append(transaction)
    else:
        invalid_transactions.append({
            "transaction": transaction,
            "reason": reason
        })

total_revenue = calculate_total_revenue(valid_transactions)
average = calculate_average_transaction(valid_transactions)
category_results = get_revenue_by_category()

category_revenue = {}

for row in category_results:
    category_revenue[row["category"]] = float(row["total_revenue"])

print("\nRevenue by category:")

for category, revenue in category_revenue.items():
    print(f"{category}: {revenue:.2f}")
if category_revenue:
    highest_category = max(category_revenue, key=category_revenue.get)
    highest_revenue = category_revenue[highest_category]

    print("\nBest performing category:")
    print(f"{highest_category}: {highest_revenue:.2f}")

print("DataPulse Analytics Report")
print("--------------------------")
print("Valid transactions:", len(valid_transactions))
print("Invalid transactions:", len(invalid_transactions))
print("Total revenue:", round(total_revenue, 2))
print("Average transaction:", round(average, 2))
save_report(
    total_revenue,
    len(valid_transactions),
    average,
    category_revenue,
    highest_category,
    invalid_transactions
)
products = get_products()

valid_products = []
invalid_products = []

for product in products:
    is_valid, reason = is_valid_product(product)

    if is_valid:
        valid_products.append(product)
    else:
        invalid_products.append({
            "product": product,
            "reason": reason
        })
save_products(valid_products)
customer_analysis = analyse_customers(transactions)

print("\nCustomer Analysis:")
print(customer_analysis)
print("Valid products:", len(valid_products))
print("Invalid products:", len(invalid_products))