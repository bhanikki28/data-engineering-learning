from dataclasses import dataclass

@dataclass
class Transaction:
    category: str
    amount: float

    def __post_init__(self):
        self.amount = float(self.amount)
        if self.amount < 0:
            raise ValueError(f"amount cannot be negative: {self.amount}")

    def is_large(self, threshold=100):
        return self.amount > threshold

if __name__ == "__main__":

    transactions = [
    
    Transaction("food", 20),
    Transaction("travel", 150),
    Transaction("food", 35),
    Transaction("bills", 90),
    Transaction("rent", 500),
    ]

    large = [t for t in transactions if t.is_large()]
    print(large)

    try:
        bad = Transaction("food", -20)
    except ValueError as e:
        print(f"Rejected: {e}")
        