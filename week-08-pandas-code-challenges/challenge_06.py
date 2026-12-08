import pandas as pd

txns = pd.DataFrame({
    "txn_id":   [301, 302, 303, 304, 305, 306],
    "cust_id":  [1, 2, 1, 3, 4, 2],
    "amount":   [120.0, 45.5, 80.0, 200.0, 60.0, 30.0],
})

customers = pd.DataFrame({
    "cust_id":  [1, 2, 3, 5],
    "name":     ["Asha", "Ravi", "Meena", "Karthik"],
    "city":     ["Melbourne", "Sydney", "Melbourne", "Brisbane"],
})

inner_df = pd.merge(txns, customers, on="cust_id" , how ="inner")
print(inner_df)
print(f"Total no of rows derived using inner join : {len(inner_df)}")
left_df = pd.merge(txns, customers, on="cust_id", how ="left")
print(left_df)
print(f"Total no of rows derived using left join : {len(left_df)}")
print(f"Total amount per city on inner join df : {inner_df.groupby('city')['amount'].sum()}")