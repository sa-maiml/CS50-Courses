import pandas as pd
import sklearn

df = pd.read_csv("AmesHousing.csv")

# Cleaning

# Getting rid of useless columns
df = df.dropna(thresh=len(df) * 0.5, axis=1)

for col in df.select_dtypes([int, float]).columns:
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(str).columns:
    df[col] = df[col].fillna(df[col].mode()[0])

df = df.drop(columns=["Order", "PID",
             "Misc Val", "Foundation"])

# Getting dummies
df = pd.get_dummies(df, dtype=int)

# Debug
# print(f"Amount of NaN: \n{df.isnull().sum()}")

# X and y split

X = df.drop(columns=["SalePrice"])
y = df["SalePrice"]

# Train test split

X_train, X_test, y_train, y_test = sklearn.model_selection.train_test_split(
    X, y, test_size=0.2)

# Learning

RFR = sklearn.ensemble.RandomForestRegressor(n_estimators=1)

RFR.fit(X_train, y_train)

KNN = sklearn.neighbors.KNeighborsRegressor(
    n_neighbors=20, weights="distance", algorithm="auto")

KNN.fit(X_train, y_train)

# k-fold cross validation

score_rfr = sklearn.model_selection.cross_val_score(
    RFR, X_train, y_train, cv=10)

score_knn = sklearn.model_selection.cross_val_score(
    KNN, X_train, y_train, cv=10)

# Prediction

y_pred_rfr = RFR.predict(X_test)

y_pred_knn = KNN.predict(X_test)

# Output

# Prediction
print(f"Predicted values for X_test by using RFR: \n{y_pred_rfr}")
print("-" * 50)
print(f"Predicted values for X_test by using KNN: \n{y_pred_knn}")
print("-" * 50)
print(f"Actual values: \n{y_test}")

# Cross validation
print("-" * 50)
print(f"Results from the cross validation with RFR: \n{score_rfr}")
print(f"Average: {score_rfr.mean()}")
print("-" * 50)
print(f"Results from the cross validation with KNN: \n{score_knn}")
print(f"Average: {score_knn.mean()}")

# Loss function
print("-" * 50)
print(
    f"RMSE for RFR: {sklearn.metrics.root_mean_squared_error(y_test, y_pred_rfr)}")
print("-" * 50)
print(
    f"RMSE for KNN: {sklearn.metrics.root_mean_squared_error(y_test, y_pred_knn)}")


# df output
print("-" * 50)
print(df)
