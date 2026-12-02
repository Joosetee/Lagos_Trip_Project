
# Lagos Ride-Hailing Trip Investigation

## Project Overview

This project explores a sample ride-hailing dataset containing 12 trips across different locations in Lagos, Nigeria.

The goal is to use Python to examine trip information, identify patterns in fares, trip types, durations and customer ratings, and create visualisations to understand the data.

## Project Objectives

The investigation focuses on:

- Identifying trips with fares of ₦5,000 or more.
- Filtering Premium ride-hailing trips.
- Identifying trips lasting less than 30 minutes.
- Finding trips with 5-star customer ratings.
- Visualising trip duration distributions using a histogram.
- Generating 100 simulated customer ratings and analysing the rating distribution.

## Tools and Libraries Used

- **Python** – Programming and data analysis.
- **Pandas** – Loading, exploring and filtering the dataset.
- **NumPy** – Generating simulated customer ratings.
- **Matplotlib** – Creating data visualisations.

## Dataset Description

The dataset is stored in `lagos_trips.csv` and contains 12 sample trip records.

The columns include:

| Column | Description |
|---|---|
| trip_id | Unique trip identifier |
| driver | Driver assigned to the trip |
| location | Trip location in Lagos |
| trip_type | Standard or Premium |
| fare | Trip fare in naira |
| duration | Trip duration in minutes |
| rating | Customer rating |

## Analysis Performed

1. Loaded and explored the dataset using Pandas.
2. Applied filtering conditions to identify expensive trips, Premium trips, short trips and 5-star trips.
3. Created a histogram to examine trip durations.
4. Generated 100 simulated customer ratings using NumPy.
5. Counted simulated 5-star ratings and ratings below 3.
6. Created a histogram to visualise the simulated ratings.

## Project Files

- `lagos_trip_investigation.py` – Python script containing the analysis.
- `lagos_trips.csv` – Dataset used for the investigation.

## How to Run the Project

1. Clone or download this repository.
2. Make sure Python is installed.
3. Install the required libraries:

   `pip install pandas numpy matplotlib`

4. Run the Python script:

   `python lagos_trip_investigation.py`

## Important Note

The dataset contains 12 sample trip records for learning and demonstration purposes. The 100 customer ratings generated in the project are simulated ratings, not actual customer feedback.

---

**Author:** Joosetee

**Project:** Lagos Ride-Hailing Trip Investigation