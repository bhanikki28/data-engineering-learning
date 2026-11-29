import csv
from transaction import Transaction
from category_summary import CategorySummary

with open("expenses.csv", "r") as f:
    transactions = [Transaction(row["category"], row["amount"]) for row in csv.DictReader(f)]

summary = CategorySummary()
for t in transactions:
    summary.add(t)
summary.report()