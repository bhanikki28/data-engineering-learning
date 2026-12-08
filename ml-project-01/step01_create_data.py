import numpy as np
import pandas as pd

rng = np.random.default_rng(42)   # fixed seed = same data every run
n = 500

customers = pd.DataFrame({
    "customer_id":  np.arange(1001, 1001 + n),
    "age":          rng.integers(21, 70, n),
    "income":       rng.normal(85000, 25000, n).clip(30000, 200000).round(-2),
    "balance":      rng.normal(15000, 10000, n).clip(0, None).round(2),
    "credit_score": rng.normal(700, 60, n).clip(450, 850).round(),
    "num_txns":     rng.poisson(30, n),
    "loan_amount":  rng.normal(30000, 15000, n).clip(5000, 100000).round(-2),
})

# Hidden "risk" rule: low credit score, big loan vs income, low balance -> riskier
risk = (
    -(customers["credit_score"] - 700) / 60
    + 3 * customers["loan_amount"] / customers["income"]
    - customers["balance"] / 15000
    + rng.normal(0, 0.5, n)          # random noise, like real life
)
customers["defaulted"] = (risk > np.quantile(risk, 0.8)).astype(int)  # riskiest 20% default

customers.to_csv("bank_customers.csv", index=False)
print("Saved bank_customers.csv")