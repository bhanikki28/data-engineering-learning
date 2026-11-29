class Transaction:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount

t1 = Transaction("food",20)
t2 = Transaction("travel", 150)

print(t1.category)
print(t2.amount)