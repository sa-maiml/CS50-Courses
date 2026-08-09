import pandas as pd
import sklearn

df = pd.read_csv("cumulative.csv")

# Cleaning

# Drop unnecessary columns
df = df.drop(columns=["rowid", "kepid", "kepoi_name",
             "kepler_name", "koi_pdisposition", "koi_score", "koi_teq_err1", "koi_teq_err2", "koi_tce_delivname"])

# NaN values
# print(f"[DEBUG] Amount of NaN before: \n{df.isnull().sum()}")

for col in df.select_dtypes([int, float]).columns:
    df[col] = df[col].fillna(df[col].median())
for col in df.select_dtypes([str, object]).columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# print(f"[DEBUG] Amount of NaN after: \n{df.isnull().sum()}")
# print(f"[DEBUG] Dtypes of the columns: \n{df.dtypes}")

# X and y split

X = df.drop(columns=["koi_disposition"])
y = df["koi_disposition"]

# Train test split

X_train, X_test, y_train, y_test = sklearn.model_selection.train_test_split(
    X, y, test_size=0.2)

# Learning
DTC = sklearn.tree.DecisionTreeClassifier()
RFC = sklearn.ensemble.RandomForestClassifier(n_estimators=300)

DTC.fit(X_train, y_train)
RFC.fit(X_train, y_train)

# cross-val-score

score_dtc = sklearn.model_selection.cross_val_score(
    DTC, X_train, y_train, cv=10)
score_rfc = sklearn.model_selection.cross_val_score(
    RFC, X_train, y_train, cv=10)

# Prediction

y_pred_dtc = DTC.predict(X_test)
y_pred_rfc = RFC.predict(X_test)

# Output

# Prediction
print(f"Predicted values for X_test using DTC: \n{y_pred_dtc}")
print("-" * 50)
print(f"Predicted values for X_test using RFC: \n{y_pred_rfc}")
print("-" * 50)
print(f"Actual values: \n{y_test}")

# Cross Validation
print("-" * 50)
print(f"Results from the cross-val using DTC: {score_dtc}")
print(f"Average: {score_dtc.mean()}")
print("-" * 50)
print(f"Results from the cross-val using RFC: {score_rfc}")
print(f"Average: {score_rfc.mean()}")

# Loss function
print("-" * 50)
print(
    f"Accuracy score of DTC: {sklearn.metrics.accuracy_score(y_test, y_pred_dtc)}")
print(
    f"Accuracy score of RFC: {sklearn.metrics.accuracy_score(y_test, y_pred_rfc)}")


# df output
print("-" * 50)
print(df)
