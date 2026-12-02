
def calculate_total_revenue(transactions):
    total = 0.0

    for transaction in transactions:
        total += float(transaction["amount"])

    return total


def calculate_average_transaction(transactions):
    if len(transactions) == 0:
        return 0.0

    total = calculate_total_revenue(transactions)
    return total / len(transactions)

def is_valid_transaction(transaction):
    required_fields = [
        "transaction_id",
        "customer_id",
        "amount",
        "category"
    ]

    for field in required_fields:
        if not transaction.get(field):
            return False, f"Missing {field}"
    try:
        amount = float(transaction["amount"])
    except (ValueError, TypeError):
        return False
    
    if amount < 0:
        return False, "Amount must be greater than zero"

    return True, "Valid"
def calculate_revenue_by_category(transactions):
    revenue_by_category = {}

    for transaction in transactions:
        category = transaction["category"]
        amount = float(transaction["amount"])

        if category not in revenue_by_category:
            revenue_by_category[category] = 0.0

        revenue_by_category[category] += amount

    return revenue_by_category
