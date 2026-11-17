import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

trips_df = pd.read_csv("lagos_trips.csv")

print(trips_df)

expensive_trips = trips_df[trips_df["fare"] >= 5000]
print(expensive_trips)

premium_trips = trips_df[
    trips_df["trip_type"] == "Premium"
]
print(premium_trips)

short_trips = trips_df[
    trips_df["duration"] < 30
]
print(short_trips)

five_star_trips = trips_df[
    trips_df["rating"] == 5
]
print(five_star_trips)

plt.hist(trips_df["duration"])
plt.title("Lagos Trip Durations")
plt.xlabel("Duration (minutes)")
plt.ylabel("Number of Trips")
plt.show()

np.random.seed(43)

simulated_ratings = []

for i in range(100):
    simulated_ratings.append(np.random.randint(1, 6))

print(simulated_ratings)

rating_5_count = 0

for rating in simulated_ratings:
    if rating == 5:
        rating_5_count += 1

print(rating_5_count)

below_3_count = 0

for rating in simulated_ratings:
    if rating < 3:
        below_3_count += 1

print(below_3_count)

plt.hist(simulated_ratings)
plt.title("Simulated Customer Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Customers")
plt.show()