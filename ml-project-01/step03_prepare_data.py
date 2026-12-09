import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("bank_customers.csv")

# 1. Features (X) and target (y)
X = df.drop(columns=["customer_id", "defaulted"])   # inputs only
y = df["defaulted"]                                  # the answer

print("Features used:", list(X.columns))
print("X shape:", X.shape, "| y shape:", y.shape)

# 2. Train / test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,       # 20% held back for the exam
    random_state=42,     # same split every run
    stratify=y           # keep the 20% default rate in BOTH parts
)

print("\nTrain:", X_train.shape, "| Test:", X_test.shape)
print("Default rate in train:", round(y_train.mean() * 100, 1), "%")
print("Default rate in test: ", round(y_test.mean() * 100, 1), "%")

from sklearn.preprocessing import StandardScaler

print("\nBEFORE scaling (train):")
print(X_train.describe().loc[["mean", "std"]].round(1))

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)   # learn mean/std from TRAIN, then apply
X_test_scaled  = scaler.transform(X_test)        # apply the SAME mean/std to test

X_train_scaled_df = pd.DataFrame(X_train_scaled, columns=X.columns)

print("\nAFTER scaling (train):")
print(X_train_scaled_df.describe().loc[["mean", "std"]].round(2))
print("\nFirst 5 scaled rows:")
print(X_train_scaled_df.head().round(2))

first = X_train.iloc[0]
avg = X_train["credit_score"].mean()
spread = X_train["credit_score"].std(ddof=0)

print("\nCustomer's credit score:", first["credit_score"])
print("Average credit score:   ", round(avg, 1))
print("Typical spread (std):   ", round(spread, 1))
print("Scaled by hand:         ", round((first["credit_score"] - avg) / spread, 2))
print("Scaled by StandardScaler:", round(X_train_scaled_df.loc[0, "credit_score"], 2))