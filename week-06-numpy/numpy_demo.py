import numpy as np

no_range = np.arange(12)
print(no_range)
print(type(no_range))
grid = no_range.reshape(3,4)
print(f"The Second row from grid: {grid[1]}")
print(f"The third row from grid: {grid[2]}")
print(f"The third row from grid using negative index: {grid[-1]}")

print(grid)
print(f"The last column from grid is {grid[:,3]}")
print(f"Retrieving the value 10 from grid : {grid[2,2]}")
print(f"Retrieving the value 6 from grid : {grid[1,2]}")