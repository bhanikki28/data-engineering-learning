import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, recall_score

df = pd.read_csv("bank_customers.csv")
X = df.drop(columns=["customer_id", "defaulted"])
y = df["defaulted"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

scaler = StandardScaler()                      # only Logistic Regression needs this
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

results = []
for name, model, Xtr, Xte in [
    ("Logistic Regression", LogisticRegression(), X_train_s, X_test_s),
    ("Tiny tree (depth 2)", DecisionTreeClassifier(max_depth=2, random_state=42), X_train, X_test),
    ("Big tree (no limit)", DecisionTreeClassifier(random_state=42), X_train, X_test),
    ("Random Forest", RandomForestClassifier(n_estimators=200, random_state=42), X_train, X_test),
]:
    model.fit(Xtr, y_train)
    pred = model.predict(Xte)
    results.append({"model": name,
                    "accuracy": accuracy_score(y_test, pred),
                    "recall": recall_score(y_test, pred),
                    "defaulters caught (of 20)": int(recall_score(y_test, pred) * 20)})

print(pd.DataFrame(results).sort_values("recall", ascending=False))