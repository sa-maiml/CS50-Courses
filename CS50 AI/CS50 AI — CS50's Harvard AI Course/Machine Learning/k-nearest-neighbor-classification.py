import sklearn

KNN = sklearn.neighbors.KNeighborsClassifier(
    10, weights="distance", algorithm="auto")

X = [
    [80, 1010], [85, 1008], [90, 1005], [70, 1015],
    [60, 1020], [95, 1002], [75, 1012], [88, 1006],
    [65, 1018], [92, 1003]
]

y = [1, 1, 1, 0, 0, 1, 0, 1, 0, 1]  # 1 = rain, 0 = no rain

KNN.fit(X, y)

print(KNN.predict([[82, 1007]]))
