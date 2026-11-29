def square(n):
    return n*n

print(square(4))

def is_even(n):
    return n % 2 == 0

print(is_even(16))


def grade_checker(score):
    if score < 0 or score > 100:
        return "Invalid Score"
    elif score >= 85:
        return "HD"
    elif score >= 75:
        return "D"
    elif score >= 65:
        return "C"
    elif score >= 50:
        return "P"
    else:
        return "N"

print(grade_checker(90))


def clean_names(names):
    names_cleansed = [name.strip().title() for name in names if name.strip()]
    return names_cleansed

names = ["  asha", "RAVI ", "", "mei  ", "   "]
print(clean_names(names))


## Summarize transactions

transactions = [
    {"category": "food", "amount": 20},
    {"category": "travel", "amount": 150},
    {"category": "food", "amount": 35},
    {"category": "bills", "amount": 90},
    {"category": "food", "amount": 12},
]

def summarize_transaction(transactions):
    count ={}
    totals={}
    for transaction in transactions:
        category = transaction["category"]
        amount = transaction["amount"]
        if category in count:
            count[category] += 1
        else:
            count[category] =1

        if category in totals:
            totals[category] += amount
        else:
            totals[category] = amount
    return count,totals

print(summarize_transaction(transactions))


## word_frequency

def word_frequency(text):
    words = text.lower().split()
    word_count = {}
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
    return word_count


print(word_frequency("The cat sat on the mat the cat was happy"))