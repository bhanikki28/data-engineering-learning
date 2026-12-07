import pandas as pd
df = pd.read_csv("expenses.csv")
food_mask = (df['category'] == 'food') & (df['amount'] > 15)
print(df[food_mask])
bills_travels_expenses_mask = (df['category'] =='bills' ) | ( df['category'] =='travel')
print(df[bills_travels_expenses_mask])
print(df[df['category'].isin(['bills','travel'])])