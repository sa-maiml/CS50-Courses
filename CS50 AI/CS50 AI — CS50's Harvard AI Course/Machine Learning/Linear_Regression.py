import sklearn

reg = sklearn.linear_model.LinearRegression(positive=True)
SVM = sklearn.svm.SVC()

X = [
    [80, 1010], [85, 1008], [90, 1005], [70, 1015],
    [60, 1020], [95, 1002], [75, 1012], [88, 1006],
    [65, 1018], [92, 1003]
]

y = [300, 140, 270, 900, 586, 382, 857, 432, 1047, 612]

reg.fit(X, y)
SVM.fit(X, y)

print("-" * 30)
print(f"Coefficients: {reg.coef_}")
print("-" * 30)
print(f"Intercept: {reg.intercept_}")

print("-" * 30)
print(f"Prediction of [89, 1000]: {reg.predict([[89, 1000]])}")
print("-" * 30)
print(f"Function: f(x) = {reg.coef_[0]}x + {reg.coef_[1]}x + {reg.intercept_}")
print("-" * 30)
