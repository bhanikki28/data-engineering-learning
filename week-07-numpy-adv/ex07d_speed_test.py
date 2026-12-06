import time
import numpy as np

nums = np.arange(1_000_000)

# 1. Python loop
start = time.time()
total = 0
for n in nums:
    total += n * 2
loop_time = time.time() - start

# 2. NumPy
start = time.time()
total = (nums * 2).sum()
numpy_time = time.time() - start

print(f"Loop:  {loop_time:.4f} seconds")
print(f"NumPy: {numpy_time:.4f} seconds")