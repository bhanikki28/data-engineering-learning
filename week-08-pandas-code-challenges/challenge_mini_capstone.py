import pandas as pd

txns = pd.DataFrame({
    "txn_id":   [1, 2, 3, 4, 5, 6, 7, 8],
    "cust_id":  [1, 2, 1, 3, 2, 3, 1, 2],
    "date":     ["2026-10-03", "2026-10-15", "2026-10-20", "2026-11-02",
                 "2026-11-11", "2026-11-18", "2026-11-25", "2026-11-28"],
    "category": [" Groceries", "dining ", "GROCERIES", "Fuel",
                 "groceries", "Dining", "fuel ", "Dining"],
    "amount":   [120.0, 85.5, None, 60.0, 140.0, 95.0, 70.0, None],
})

customers = pd.DataFrame({
    "cust_id": [1, 2, 3],
    "name":    ["Asha", "Ravi", "Meena"],
    "city":    ["Melbourne", "Sydney", "Melbourne"],
})

# 1. Clean Category and strip the white spaces
txns['category'] = txns['category'].str.strip().str.lower()
print(txns)
print("Unique values for category in txns")
print(txns['category'].unique())

# 2. Convert date column to date_time
print(txns.dtypes)
txns['date'] = pd.to_datetime(txns['date'])
print(txns.dtypes)
txns['month'] = txns['date'].dt.month_name()
print(txns)

# 3. Fill the Missing Values
print("Before filling the missing values for amount in txns df")
print(txns)
txns['amount'] = txns['amount'].fillna(txns['amount'].median())
print("After filling the missing values for amount in txns using median of amount")
print(txns)


# 4. Merge transactions 
print('Merge transactions')
txns_full = txns.merge(customers, on='cust_id',how='left')
print(txns_full)

# 5. Grouping
print('Total spend per category using pandas groupby and order by desc')
print(txns_full.groupby('category')['amount'].sum().sort_values(ascending=False))

# 6. Pivot
print("Pivoting ")
pivot = txns_full.pivot_table(
    index="city",
    columns="month",
    values="amount",
    aggfunc="sum",
    fill_value=0
)[["October","November"]]
print(pivot)

# 7. Save to CSV
pivot.to_csv('monthly_summary.csv')
check = pd.read_csv('monthly_summary.csv')
print(check)

