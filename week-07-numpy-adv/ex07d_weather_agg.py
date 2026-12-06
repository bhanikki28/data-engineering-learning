import numpy as np

weather = np.array([
    [19.7, 4.9],     # Melbourne: temperature, wind
    [25.7, 12.7],    # Sydney
    [21.8, 19.4],    # Perth
    [25.8, 15.6],    # Madurai
])

print(f"Average Temperature is {weather[:,0].mean()}")
print(f"Average wind speed is {weather[:,1].mean()}")

print(f"Maximum Temperature is {weather[:,0].max()}")
print(f"Maximum wind speed is {weather[:,1].max()}")