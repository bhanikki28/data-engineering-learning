import numpy as np

weather = np.array([
    [19.7, 4.9],     # Melbourne
    [25.7, 12.7],    # Sydney
    [21.8, 19.4],    # Perth
    [25.8, 15.6],    # Madurai
])

print(f"The shape of weather grid is {weather.shape}")
print(f"The temperature column is {weather[:,0]}")
print(f"The windspeed column is {weather[:,1]}")
print(f"The weather data for perth is {weather[2]}")