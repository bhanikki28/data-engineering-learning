from dataclasses import dataclass

@dataclass
class Account:
    owner:str
    balance:float

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if( amount > self.balance):
            raise ValueError("Not Enough Funds")

        self.balance -= amount
        

acc = Account("Janani", 1000)
acc.deposit(500)
try:
    acc.withdraw(10000)
except ValueError as e:
     print(f"Rejected:{e}")
     
print(acc.owner)      # Janani
print(acc.balance)    # 1000
print(acc)