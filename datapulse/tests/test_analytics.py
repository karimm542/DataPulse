from datapulse.analytics import calculate_total_revenue
from datapulse.analytics import calculate_average_transaction
def test_calculate_total_revenue():
    transactions = [
        {"amount": "100"},
        {"amount": "200"},
        {"amount": "50"}
    ]

    result = calculate_total_revenue(transactions)

    assert result == 350.0
def test_calculate_average_transaction():
    transactions = [
        {"amount": "100"},
        {"amount": "200"},
        {"amount": "50"}
    ]

    result = calculate_average_transaction(transactions)

    assert result == 350 / 3