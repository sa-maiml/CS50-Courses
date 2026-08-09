import pandas as pd
import sklearn

df = pd.read_csv("titanic.csv")

# Cleaning

# Dropping useless columns
df = df.drop(columns=["PassengerId", "Name", "Ticket", "Cabin", "Embarked"])

# Turning Sex into a dummy
sex = pd.get_dummies(df["Sex"], dtype=int)
df = df.drop(columns=["Sex"])

df = pd.concat([df, sex], axis=1)

# Dropping rows with missing values
# print(f"Amount of NaN before: \n{df.isnull().sum()}")
df["Age"] = df["Age"].fillna(df["Age"].median())
# print(f"Amount of NaN after: \n{df.isnull().sum()}")

# X and y split

X = df.drop(columns=["Survived"])
y = df["Survived"]

# Train test split

X_train, X_test, y_train, y_test = sklearn.model_selection.train_test_split(
    X, y, test_size=0.2)

# Learning

RFC = sklearn.ensemble.RandomForestClassifier(
    n_estimators=500, criterion="gini")

RFC.fit(X_train, y_train)

# k-fold cross validation

score = sklearn.model_selection.cross_val_score(RFC, X_train, y_train, cv=5)

# Prediction

y_pred = RFC.predict(X_test)

print(f"Prediction of X_test: \n{y_pred}")
print("-" * 50)
print(f"Actual values: \n{y_test}")

# Output

# Loss function
print("-" * 50)
print(f"Loss function: {sklearn.metrics.accuracy_score(y_test, y_pred)}")

# cross validation
print("-" * 50)
print(f"Results from the cross validation: {score}")
print(f"Average over those results: {score.mean()}")

# Feature importances
print("-" * 50)
print(dict(zip(X.columns, RFC.feature_importances_)))

# Specific person prediction
print("-" * 50)
male = pd.DataFrame({"Pclass": [3], "Age": [25], "SibSp": [0],
                     "Parch": [0], "Fare": [7.50], "female": [0], "male": [1]})
print(f"Prediction of the specific male: {RFC.predict(male)}")
female = pd.DataFrame({"Pclass": [1], "Age": [35], "SibSp": [0], "Parch": [
                      0], "Fare": [100.0], "female": [1], "male": [0]})
print(f"Prediction of the specific female: {RFC.predict(female)}")


print("-" * 50)
print(df)
