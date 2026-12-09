import pandas as pd

customers = pd.DataFrame({
    "name":  ["  asha KUMAR", "Ravi singh ", "MEENA raj", "karthik R"],
    "email": ["Asha.K@Gmail.com", "ravi@bank.com.au", " MEENA@yahoo.com", "karthik@bank.com.au"],
    "phone": ["0412 345 678", "0423-111-222", "0434555666", "0412 999 000"],
})

# 1. Clean name: strip leading/trailing spaces and convert to Title Case
customers["name"] = customers["name"].str.strip().str.title()

# 2. Clean email: strip spaces and convert to lowercase
customers["email"] = customers["email"].str.strip().str.lower()

# 3. Clean phone: remove all spaces and dashes
customers["phone"] = customers["phone"].str.replace(r"[\s-]", "", regex=True)

# 4. Add domain column from the text after '@'
customers["domain"] = customers["email"].str.split("@").str[1]

# 5. Filter for customers with domain 'bank.com.au'
bank_customers = customers[customers["domain"] == "bank.com.au"]

print(customers)
print("##### Bank Customers Only")
print(bank_customers)