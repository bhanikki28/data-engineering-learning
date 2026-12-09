import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("bank_customers.csv")
X = df.drop(columns=["customer_id", "defaulted"])
y = df["defaulted"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

for depth in [2, None]:          # None = no limit
    tree = DecisionTreeClassifier(max_depth=depth, random_state=42)
    tree.fit(X_train, y_train)

    print(f"\nmax_depth = {depth}")
    print("  questions deep:", tree.get_depth())
    print("  final answer boxes:", tree.get_n_leaves())
    print("  TRAIN accuracy:", accuracy_score(y_train, tree.predict(X_train)))
    print("  TEST accuracy: ", accuracy_score(y_test, tree.predict(X_test)))