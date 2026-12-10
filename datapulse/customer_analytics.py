
import pandas as pd


def analyse_customers(transactions):
    df = pd.DataFrame(transactions)

    customer_analysis = df.groupby("customer_id").agg(
        total_spent=("amount", "sum"),
        transaction_count=("transaction_id", "count"),
        average_spent=("amount", "mean")
    )

    customer_analysis = customer_analysis.sort_values(
        by="total_spent",
        ascending=False
    )

    customer_analysis["average_spent"] = (
        customer_analysis["average_spent"].round(2)
    )
    customer_analysis["segment"] = (
    customer_analysis["total_spent"].apply(classify_customer)
)
    return customer_analysis
def classify_customer(total_spent):
    if total_spent >= 250:
        return "High Value"
    elif total_spent >= 150:
        return "Medium Value"
    else:
        return "Low Value"