import pandas as pd

data = {
    "txn_id":   [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "date":     ["2026-11-01", "2026-11-01", "2026-11-03", "2026-11-05", "2026-11-08",
                 "2026-11-10", "2026-11-12", "2026-11-15", "2026-11-20", "2026-11-28"],
    "customer": ["Asha", "Ravi", "Asha", "Meena", "Ravi",
                 "Asha", "Meena", "Ravi", "Asha", "Meena"],
    "type":     ["debit", "credit", "debit", "debit", "debit",
                 "credit", "debit", "debit", "debit", "credit"],
    "category": ["groceries", "salary", "fuel", "groceries", "dining",
                 "refund", "fuel", "groceries", "dining", "salary"],
    "amount":   [82.5, 4200.0, 65.0, 120.75, 48.0, 25.0, 70.0, 95.4, 60.0, 3900.0],
}

txns = pd.DataFrame(data)

# 1. Show all transactions
print(txns.sort_values(['amount'], ascending=False))

# 2. Show the 3 smallest transactions
print(txns.sort_values(['amount'], ascending=True).head(3))

# 3. Show the total amount per customer
print(txns.groupby('customer')['amount'].sum())

# 4. Show the total amount per debit type
print('Total per type')
print(txns.groupby('type')['amount'].sum())


# 5. Total spend per category for Debit
debit_txns_mask = txns['type'] == 'debit'
print("Debit Transactions")
print(txns[debit_txns_mask].groupby('category')['amount'].sum().sort_values(ascending=False))

