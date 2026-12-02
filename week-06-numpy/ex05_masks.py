import numpy as np

amounts = np.array([20, 150, 35, 90, 12])

print(f"Printing the amounts over 30 : {amounts[amounts > 30]}")
print(f"Printing the amounts less than 30 : {amounts[amounts < 30]}")
print(f"Total no of amounts over 30 : {len(amounts[amounts > 30])}")

print(amounts[(amounts > 30) & (amounts < 100)])     # between 30 and 100
print(amounts[(amounts < 20) | (amounts > 100)])     # under 20 OR over 100