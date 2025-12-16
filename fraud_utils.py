import csv
from datetime import datetime

def log_time(func):
    def wrapper(*args, **kwargs):
        print(f"[{datetime.now()}] Running: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log_time
def load_transactions(filename="transactions.csv"):
    txns = []
    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["amount"] and row["location"] and row["time"]:
                txns.append(row)
    return txns

quick_check = lambda amount: amount > 10000
