import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("bank_customers.csv")
X = df.drop(columns=["customer_id", "defaulted"])
y = df["defaulted"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

forest = RandomForestClassifier(n_estimators=200, random_state=42)
forest.fit(X_train, y_train)

customers = X_test.loc[[56, 125, 474]]          # A, B, C
votes_for_default = (forest.predict_proba(customers)[:, 1] * 200).round()

for name, votes in zip(["A", "B", "C"], votes_for_default):
    decision = "DEFAULT" if votes > 100 else "no default"
    print(f"Customer {name}: {int(votes)} of 200 trees say default -> {decision}")