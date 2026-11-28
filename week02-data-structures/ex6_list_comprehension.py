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


## squaring the nums array using list comprehension
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
nums_squared = [num **2 for num in nums]
print(nums_squared)

## filter the nums for even numbers only

even_nums = [num for num in nums if num %2 ==0]
print(even_nums)


## Dealing with Spaces

names = ["  asha", "RAVI ", "", "mei  ", "   "]
print(names)
names_cleansed = [name.strip().title() for name in names if name.strip()]
print(names_cleansed)

## Parsing dict and filtering out high amount transaction > 30

transactions = [
    {"category": "food", "amount": 20},
    {"category": "travel", "amount": 150},
    {"category": "food", "amount": 35},
    {"category": "bills", "amount": 90},
    {"category": "food", "amount": 12},
]

high_amounts = [transaction["amount"] for transaction in transactions if transaction["amount"] > 30]
print(high_amounts)


## Count 

words = ["data", "python", "sql", "pandas"]
word_lengths = {word:len(word) for word in words}
print(word_lengths)