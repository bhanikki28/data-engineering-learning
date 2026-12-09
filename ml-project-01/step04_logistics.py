import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.metrics import recall_score, precision_score


# --- Preparation (same as Step 3) ---
df = pd.read_csv("bank_customers.csv")
X = df.drop(columns=["customer_id", "defaulted"])
y = df["defaulted"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# --- 1. Train (the model studies the 400 training customers) ---
model = LogisticRegression()
model.fit(X_train_scaled, y_train)

# --- 2. Predict (the exam: 100 customers it has never seen) ---
y_pred = model.predict(X_test_scaled)

# --- 3. Mark the exam ---
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nConfusion matrix:")
print(confusion_matrix(y_test, y_pred))
print("\nClassification report:")
print(classification_report(y_test, y_pred))

# --- 4. What did the model learn? ---
weights = pd.Series(model.coef_[0], index=X.columns).sort_values()
print("\nLearned weights:")
print(weights.round(2))


probs = model.predict_proba(X_test_scaled)[:, 1]   # probability of default for each customer

print("\nThreshold | caught | missed | false alarms | recall | precision")
for t in [0.5, 0.4, 0.3, 0.2]:
    pred = (probs >= t).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    print(f"   {t}    |   {tp}   |   {fn}    |      {fp}      |  {recall_score(y_test, pred):.2f}  |  {precision_score(y_test, pred):.2f}")