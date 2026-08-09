import pandas as pd
import sklearn

df = pd.read_csv("6 class csv.csv")

# Overview over the dataset

# print(f"Amount of rows: {len(df)}")
# print(f"Amount of missing values: {df.isnull().sum()}")

# Convert series with dtype str into dummies

# colors = pd.get_dummies(df["Star color"], dtype=int)
# spectrals = pd.get_dummies(df["Spectral Class"], dtype=int)
# df = pd.concat([df, colors, spectrals], axis=1)
# df = df.drop(columns=["Star color", "Spectral Class"])
# Debug info:
# print(f"Dtypes of df: {df.dtypes}")

# df without colors and spectral class due to the noise they create
df = df.drop(columns=["Star color", "Spectral Class"])

# X and y split

X = df.drop(columns=["Star type"])
y = df["Star type"]

# Train test split

X_train, X_test, y_train, y_test = sklearn.model_selection.train_test_split(
    X, y, test_size=0.2)
# Debug info:
# print(f"Amount of rows for train: {len(X_train)}")
# print(f"Amount of rows for test: {len(y_test)}")

# KNN algorithm

# Initiate model
KNN = sklearn.neighbors.KNeighborsClassifier(
    n_neighbors=7, algorithm="brute", weights="distance")

# Train model
KNN.fit(X_train, y_train)

# k-fold cross-validation

score = sklearn.model_selection.cross_val_score(KNN, X_train, y_train, cv=5)

# Prediction
y_pred = KNN.predict(X_test)
y_true = y_test

print(
    f"Prediction of the test data: \n{y_pred}")
print("-" * 50)
print(f"Actual values: \n{y_true}")

# Loss function

print("-" * 50)
print(
    f"Accuracy of the model: \n{sklearn.metrics.accuracy_score(y_true, y_pred)}")
print("-" * 50)
print(f"Results from k-fold cross_val: {score}")
print(f"Average over the results: {score.mean()}")


print("-" * 50)
print(f"Dataset: \n{df}")
