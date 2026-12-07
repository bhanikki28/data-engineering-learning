import pandas as pd

df = pd.read_csv("expenses.csv")
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe().T)