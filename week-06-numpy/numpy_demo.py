import numpy as np


a = np.array([[1, 2, 3],
              [4, 5, 6]])

print(a.shape)    # (2, 3)  → 2 rows, 3 columns
print(a.ndim)     # 2       → number of dimensions
print(a.dtype)    # int64   → the data type of every element
print(a.size)     # 6       → total elements


a = np.arange(1, 11)
print(a)
print(a.shape)
print(a.dtype)
print(a.size)

b = np.linspace(0, 100, 5)
print(b)

a = np.arange(12)
grid = a.reshape(3, 4)
print(grid)