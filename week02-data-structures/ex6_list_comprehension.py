amounts = [20, 150, 35, 90]
doubled = []
for amount in amounts:
    doubled.append(amount * 2)
print(doubled)

## List comprehension demo
doubled_comprehension = [amount * 2 for amount in amounts]
print(doubled_comprehension)

## dict comprehension

transactions = [
    {"category": "food", "amount": 20},
    {"category": "travel", "amount": 150},
    {"category": "food", "amount": 35},
]

food_transactions = [t for t in transactions if t["category"] == "food"]
print(food_transactions)
