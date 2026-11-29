class CategorySummary:
    def __init__(self):
        self.counts = {}
        self.totals = {}

    def add(self, transaction):
        category = transaction.category
        self.counts[category] = self.counts.get(category,0) +1
        self.totals[category]= self.totals.get(category,0) + transaction.amount
        # update self.counts and self.totals

    def report(self):
        for category in self.totals:
            print(f"{category}: {self.counts[category]} txns, ${self.totals[category]:.2f}")

      