import numpy as np

weather = np.array([
    [19.7, 4.9],     # Melbourne
    [25.7, 12.7],    # Sydney
    [21.8, 19.4],    # Perth
    [25.8, 15.6],    # Madurai
])
temperature = weather[:,0]
print(f"Cities data having temperature more than 20 : {weather[temperature > 20]}")
print(f"Total no of cities having temperature more than 20: {len(temperature[temperature > 20])}")