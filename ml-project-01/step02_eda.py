import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("bank_customers.csv")

# Chart 1 - matplotlib: how are credit scores spread?
plt.figure(figsize=(8, 5))
plt.hist(df["credit_score"], bins=30, color="steelblue", edgecolor="white")
plt.title("Distribution of credit scores")
plt.xlabel("Credit score")
plt.ylabel("Number of customers")
plt.savefig("chart01_credit_score_hist.png", dpi=120, bbox_inches="tight")
plt.show()

# Chart 2 - seaborn: same chart, split by default status
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="credit_score", hue="defaulted", bins=30, kde=True)
plt.title("Credit score: defaulters vs non-defaulters")
plt.savefig("chart02_credit_score_by_default.png", dpi=120, bbox_inches="tight")
plt.show()

# Chart 3 - seaborn boxplot: loan amount for each group
plt.figure(figsize=(6, 5))
sns.boxplot(data=df, x="defaulted", y="loan_amount")
plt.title("Loan amount by default status")
plt.savefig("chart03_loan_by_default.png", dpi=120, bbox_inches="tight")
plt.show()

# Chart 4 - correlation heatmap
corr = df.drop(columns=["customer_id"]).corr()

plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.title("Correlation between features")
plt.savefig("chart04_correlation.png", dpi=120, bbox_inches="tight")
plt.show()