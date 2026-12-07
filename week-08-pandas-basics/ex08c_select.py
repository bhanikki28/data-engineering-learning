import pandas as pd
df = pd.read_csv("expenses.csv")
print(df['category'])
print(f'Printing the last row using iloc {df.iloc[-1]}')
print(df.loc[0:2,['date','amount']])