import pandas as pd
pd.set_option("display.max_columns", None)

customer_df = pd.read_csv('bank_customers.csv')
print(f"Shape : {customer_df.shape}\n")
print("###### First 5 Rows ######")
print(customer_df.head(5))

print("\n###### Default counts ######")
print(customer_df['defaulted'].value_counts())
print("\n###### Default counts percentage######")
print(customer_df['defaulted'].value_counts(normalize=True) * 100)


# 3. side-by-side comparison in one table
print("\n###### Defaulted Features comparsion ######")
print(customer_df.groupby("defaulted")[['credit_score','loan_amount','balance']].mean().round(1))