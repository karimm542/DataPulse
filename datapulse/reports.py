def save_report(total_revenue, transaction_count, average, category_revenue, highest_category,invalid_transactions):
    with open("output/analytics_report.txt", "w") as file:
        if transaction_count == 0:
            file.write("No valid transactions available.\n")
            return
        file.write("DATAPULSE ANALYTICS REPORT\n")
        file.write("--------------------------\n")

        file.write(f"Total revenue: {total_revenue:.2f}\n")
        file.write(f"Number of transactions: {transaction_count}\n")
        file.write(f"Average transaction: {average:.2f}\n")

        file.write("\nREVENUE BY CATEGORY\n")

        sorted_categories = sorted(
            category_revenue.items(),
            key=lambda item: item[1],
            reverse=True
    )

        for category, revenue in sorted_categories:
            percentage = (revenue / total_revenue) * 100
            file.write(f"{category}: {revenue:.2f} ({percentage:.1f}%)\n")

        file.write("\nBEST PERFORMING CATEGORY\n")
        file.write(f"{highest_category}: {category_revenue[highest_category]:.2f}\n")
        if not  invalid_transactions :
                file.write("No invalid valid transactions found.\n")
        else:
          for item in invalid_transactions:
                file.write(f"transaction: {item["transaction"]} reason : {item["reason"]}\n")