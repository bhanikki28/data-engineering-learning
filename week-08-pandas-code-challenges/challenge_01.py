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

# 1. converting dictionary into DataFrame called txns
txns = pd.DataFrame(data)
print(txns)

# 2. Print how many rows and columns it has
print(f"txns data frame has {txns.shape[0]} rows")
print(f"txns data frame has {txns.shape[1]} columns")

# 3. Printing the dataframe dtypes
print(f"txns dataframe column types are {txns.dtypes}")

# 4. Printing the first 3 rows
print(f"Printing the txns dataframe first 3 rows : {txns.head(3)}")

# 5. Printing the Summary Statistics for the numeric columns
print(f"Statistics for the txns dataframe : {txns.describe()}")
