import pandas as pd
import sklearn

data = {
    "StudyHours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 2, 4, 6, 8, 10],
    "Attendance": [60, 65, 70, 75, 80, 85, 90, 92, 95, 98, 55, 72, 83, 91, 97],
    "PrevScore":  [40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 35, 52, 63, 74, 88],
    "Pass":       [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1]
}

df = pd.DataFrame(data)

# X and y split

X = df.drop(columns=["Pass"])
y = df["Pass"]

# Train test split

X_train, X_test, y_train, y_test = sklearn.model_selection.train_test_split(
    X, y, test_size=0.2)

# Learning

RFC = sklearn.ensemble.RandomForestClassifier(n_estimators=100)

RFC.fit(X_train, y_train)

# cross-validation

score = sklearn.model_selection.cross_val_score(RFC, X, y, cv=5)

# Prediction

y_pred = RFC.predict(X_test)

# Output

# Prediction
print(f"Predicted values of X_test using RFC: \n{y_pred}")
print("-" * 50)
print(f"Actual values: \n{y_test}")

# Loss function
print("-" * 50)
print(f"Accuracy score: {sklearn.metrics.accuracy_score(y_test, y_pred)}")

# cross val
print("-" * 50)
print(f"Results from the cross-validation: {score}")
print(f"Average: {score.mean()}")


print("-" * 50)
print(df)
