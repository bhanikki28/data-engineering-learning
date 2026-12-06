import numpy as np

prices = np.array([10, 20, 30, 40])
qty = np.array([2, 5, 1, 3])
total_price = prices * qty
print(f"The total price per quantity is {total_price}")
print(f"Grand Total is :{total_price.sum()}")