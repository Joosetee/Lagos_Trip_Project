# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the Lagos ride-hailing dataset
trips_df = pd.read_csv("lagos_trips.csv")

# View the dataset
print(trips_df)

# Find trips with fares of ₦5,000 or more
expensive_trips = trips_df[trips_df["fare"] >= 5000]
print(expensive_trips)


# Find Premium trips
premium_trips = trips_df[
    trips_df["trip_type"] == "Premium"
]
print(premium_trips)


# Find trips that lasted less than 30 minutes
short_trips = trips_df[
    trips_df["duration"] < 30
]
print(short_trips)


# Find trips with a 5-star rating
five_star_trips = trips_df[
    trips_df["rating"] == 5
]
print(five_star_trips)


# Create a histogram of trip durations
plt.hist(trips_df["duration"])

# Add a title to the histogram
plt.title("Lagos Trip Durations")

# Label the x-axis
plt.xlabel("Duration (minutes)")

# Label the y-axis
plt.ylabel("Number of Trips")

# Display the histogram
plt.show()


# Set the random seed
np.random.seed(43)


# Create an empty list for simulated ratings
simulated_ratings = []


# Generate 100 random ratings
for i in range(100):
    simulated_ratings.append(np.random.randint(1, 6))


# Print the simulated ratings
print(simulated_ratings)


# Start a counter for 5-star ratings
rating_5_count = 0


# Count how many ratings are exactly 5
for rating in simulated_ratings:
    if rating == 5:
        rating_5_count += 1


# Print the number of 5-star ratings
print(rating_5_count)


# Start a counter for ratings below 3
below_3_count = 0


# Count how many ratings are below 3
for rating in simulated_ratings:
    if rating < 3:
        below_3_count += 1


# Print the number of ratings below 3
print(below_3_count)


# Create a histogram of the simulated ratings
plt.hist(simulated_ratings)

# Add a title
plt.title("Simulated Customer Ratings")

# Label the x-axis
plt.xlabel("Rating")

# Label the y-axis
plt.ylabel("Number of Customers")

# Display the histogram
plt.show()