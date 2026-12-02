import numpy as np
amounts = np.array(["20", "35", "12"])
print(amounts.dtype)
numbers = amounts.astype(float)
print(numbers.dtype)
print(numbers.sum())