import pandas as pd
import sklearn

# Import CSV
df = pd.read_csv("anime.csv", index_col="name")

# Drop unnecessary columns
df = df.drop(columns=["anime_id", "members"])

# Drop rows with missing values
# print(f"Before dropna: \n{df.isnull().sum()}")
df = df.dropna()
# print(f"After dropna: \n{df.isnull().sum()}")
# print(f"Rows remaining: {len(df)}")

# Dealing with "Unknown" in series of episodes
# print(df["episodes"].dtype)  # --> confirm that there are missing ratings

df["episodes"] = pd.to_numeric(df["episodes"], errors="coerce")
# print(f"Amount of missing values before dropna: \n{df.isnull().sum()}")
df = df.dropna()
# print(f"After dropna: \n{df.isnull().sum()}")
# print(f"Rows remaining: {len(df)}")
# print(f"dtype after: {df["episodes"].dtype}")

# Turn the genres into columns

# Genre column
genres = df["genre"].str.get_dummies(sep=", ")
df = pd.concat([genres, df], axis=1)
df = df.drop(columns=["genre"])

# Type column
types = pd.get_dummies(df["type"], dtype=int)
df = pd.concat([df, types], axis=1)
df = df.drop(columns=["type"])

# print(f"Dtypes of the df: {df.dtypes}")
# print(f"Rows remaining: {len(df)}")


# X and y split

y = df["rating"]
X = df.drop(columns=["rating"])

# train_test_split

X_train, X_test, y_train, y_test = sklearn.model_selection.train_test_split(
    X, y, test_size=0.2)
# Debug:
# print(f"len(X_train): {len(X_train)}")
# print(f"len(X_test): {len(X_test)}")

# Learning

lin_reg = sklearn.linear_model.LinearRegression()

lin_reg.fit(X_train, y_train)

# Prediction

prediction = lin_reg.predict(X_test)
print(
    f"Prediction of the test data: \n{prediction}")
print("-" * 50)
# print(f"Actual values: \n{y_test.iloc[:11]}") # Comparison

# Loss Evaluation

print(
    f"RMSE: {sklearn.metrics.root_mean_squared_error(y_test, prediction)}")
