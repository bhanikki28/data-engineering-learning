import numpy as np

amounts = np.array([20, 150, 35, 90, 12])


print(amounts[(amounts > 30) & (amounts < 100)])     # between 30 and 100
print(amounts[(amounts < 20) | (amounts > 100)])     # under 20 OR over 100