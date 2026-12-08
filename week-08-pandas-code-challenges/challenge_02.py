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

# 1. Printing only the customer and amount columns
txns = pd.DataFrame(data)
print(f"Customer/Amount : {txns[['customer','amount']]}")

# 2. Masking only debit transactions 
debit_transaction_mask = txns['type'] == 'debit'
print(f"Printing only the debit transactions : {txns[debit_transaction_mask]}")

# 3. Transactions by Asha and debit over 60

debit_transactions_for_asha_mask = (txns['customer'] == 'Asha') & (txns['type'] == 'debit' ) & (txns['amount'] > 60)
print(f"Printing only the debit transactions over 60 for Asha: {txns[debit_transactions_for_asha_mask]}")

#4. Fuel isin

fuel_or_groceries_mask = txns['category'].isin(['groceries','fuel'])
print(f"Fuel or grocery transactions : {txns[fuel_or_groceries_mask]}")

#5. Third row of the df using iloc
print(f"Third row of the txns : {txns.iloc[2]}")
