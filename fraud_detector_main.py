from transaction_class import Transaction
from fraud_utils import load_transactions, quick_check
import matplotlib.pyplot as plt

def main():
    txns = load_transactions()
    fraud_cases = []

    for row in txns:
        txn = Transaction(row["txn_id"], row["amount"], row["location"], row["time"])

        if quick_check(txn.amount):
            txn.detect_fraud()
            txn.alert_fraud()
            txn.log_fraud_cases()
            fraud_cases.append(txn)

    # Pie chart
    levels = [t.calculate_risk() for t in fraud_cases]
    labels = ["LOW", "MEDIUM", "HIGH"]
    counts = [levels.count("LOW"), levels.count("MEDIUM"), levels.count("HIGH")]

    plt.figure(figsize=(5,5))
    plt.pie(counts, labels=labels, autopct='%1.1f%%')
    plt.title("Fraud Risk Levels")
    plt.show()

    # Bar chart
    plt.figure(figsize=(7,5))
    plt.bar([t.txn_id for t in fraud_cases], [t.amount for t in fraud_cases])
    plt.xlabel("Transaction ID")
    plt.ylabel("Amount")
    plt.title("High-Risk Transactions")
    plt.show()

if __name__ == "__main__":
    main()

