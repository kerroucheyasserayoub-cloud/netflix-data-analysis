import pandas as pd
import matplotlib.pyplot as plt

# Read in the Netflix CSV as a DataFrame
netflix_df = pd.read_csv("netflix_data.csv")

# Filter only movies
movies_df = netflix_df[netflix_df["type"] == "Movie"]

# Filter movies from the 1990s (1990-1999)
movies_90s = movies_df[
    (movies_df["release_year"] >= 1990) & 
    (movies_df["release_year"] <= 1999)
]

# 1) Most frequent movie duration
duration = movies_90s["duration"].mode()[0]
print(f"Most frequent duration: {duration}")

# 2) Short action movies (less than 90 min)
short_action_movies = movies_90s[
    (movies_90s["genre"] == "Action") &
    (movies_90s["duration"] < 90)
]
short_movie_count = len(short_action_movies)
print(f"Short action movies count: {short_movie_count}")