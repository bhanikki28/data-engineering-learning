import pandas as pd
import numpy as np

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
txns['date'] = pd.to_datetime(txns['date'])
print(txns.dtypes)

txns['day_name'] = txns['date'].dt.day_name()
print(txns)

txns['signed_amount'] = np.where(txns['type']=='debit' , -txns['amount'], txns['amount'])
print(txns)

print(txns.groupby('customer')['signed_amount'].sum())