import csv
def load_transactions(file_path):
    transactions = []

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            transactions.append(row)

    return transactions
