import pandas as pd

loans = pd.DataFrame({
    "customer":     ["Asha", "Ravi", "Meena", "Karthik", "Priya", "Arjun"],
    "income":       [85000, 52000, 120000, 40000, 95000, 60000],
    "loan_amount":  [30000, 35000, 40000, 25000, 60000, 20000],
    "credit_score": [720, 580, 760, 640, 700, 650],
})

def risk_band(row):
    if row["credit_score"] < 600:
        return "High"
    elif row["loan_amount"] / row['income'] > 0.5:
        return "Medium"
    else:
        return "Low"
        

loans["risk"] = loans.apply(risk_band, axis=1)            # axis=1 = one ROW at a time

loans["loan_display"] = loans["loan_amount"].apply(lambda x: f"${x:,}")

print(loans)
print(loans["risk"].value_counts())    # Low 3, Medium 2, High 1