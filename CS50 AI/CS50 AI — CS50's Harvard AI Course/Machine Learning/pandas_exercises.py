import pandas as pd

"""
Exercise #1
"""

data = {"Anime": ["Naruto", "Steins;Gate", "One Piece", "Death Note"],
        "Genre": ["Action", "Sci-Fi", "Action", "Thriller"],
        "Episodes": [220, 24, 1000, 37],
        "Rating": [7.9, 9.1, 8.7, 8.9]}

df = pd.DataFrame(data)

df = df.set_index("Anime")

df_great_rating = df[df["Rating"] > 8.5]

df_mean = df["Rating"].mean(numeric_only=True)

print(df_great_rating)
print("-" * 30)
print(f"Average Rating: {df_mean}")


"""
Exercise #2
"""

df["Binge_Worthy"] = (df["Rating"] > 8.0) & (df["Episodes"] > 50)
print("-" * 30)
print(df)
