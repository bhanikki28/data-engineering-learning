import csv

class Transaction:
    def __init__(self, category, amount):
        amount = float(amount)
        if amount < 0:
            raise ValueError(f"amount cannot be negative: {amount}")
        self.category = category
        self.amount = amount
   
    
    def __repr__(self):
        return f"Transaction({self.category!r}, {self.amount})"

    def is_large(self, threshold=100):
        return self.amount > threshold

with open("expenses.csv", "r") as f:
    transactions = [Transaction(row["category"], row["amount"]) for row in csv.DictReader(f)]

print(transactions)