import csv
from datetime import datetime

class Transaction:
    def __init__(self, txn_id, amount, location, time):
        self.txn_id = txn_id
        self.amount = float(amount)
        self.location = location
        self.time = time
        self.is_fraud = False

    def detect_fraud(self):
        if self.amount > 10000:  
            self.is_fraud = True
        return self.is_fraud

    def calculate_risk(self):
        if self.amount > 15000:
            return "HIGH"
        elif self.amount > 7000:
            return "MEDIUM"
        else:
            return "LOW"

    def alert_fraud(self):
      if self.is_fraud:
        print(f"ALERT! Fraud in {self.txn_id} | Amount: {self.amount} | Location: {self.location} | Time: {self.time}")


    def log_fraud_cases(self, filename="fraud_log.csv"):
        if self.is_fraud:
            with open(filename, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([self.txn_id, self.amount, self.location, self.time, datetime.now()])
