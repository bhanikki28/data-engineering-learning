import numpy as np

x = np.array([10, 20, 30])
y = np.array([10, 20, 30.5])

print(x.dtype)
print(y.dtype)
print(y)


amounts = np.array(["20", "35", "12"])
print(amounts.dtype)
numbers = amounts.astype(float)
print(numbers.dtype)
print(numbers.sum())