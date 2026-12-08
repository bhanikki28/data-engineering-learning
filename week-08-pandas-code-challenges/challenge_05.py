import pandas as pd

data = {
    "txn_id":   [201, 202, 203, 204, 205, 206, 207, 208],
    "customer": ["Asha", "Ravi", None, "Meena", "Ravi", "Asha", "Meena", None],
    "category": ["groceries", "fuel", "dining", None, "groceries", "fuel", "dining", "groceries"],
    "amount":   [55.0, None, 42.5, 88.0, None, 61.0, 39.0, 70.0],
}
txns = pd.DataFrame(data)
print(txns)
print('Missing values per column')
print(txns.isna().sum())
print(txns[txns['amount'].isna()])

print('Fill the missing amount')
txns['amount'] = txns['amount'].fillna(txns['amount'].median())
print(txns)

print("Fill the miss category with unknown text")
txns['category'] = txns['category'].fillna('unknown')
print(txns)
txns = txns.dropna(subset=['customer'])
print(txns.shape)
print(txns)