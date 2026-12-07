import pandas as pd
df = pd.read_csv("expenses.csv")
print(df.sort_values('amount',ascending=False).head(2))
print(df)
print(f"Total amount by category : {df.groupby('category')['amount'].sum()}")
print(f"Average amount per category: {df.groupby('category')['amount'].mean()}")
print(f"Expenses per category: {df.groupby('category')['amount'].count()}")