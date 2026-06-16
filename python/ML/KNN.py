from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=200, n_features=5, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# KNN is distance based so scaling is critical
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)  # fit on train only, transform both
X_test = scaler.transform(X_test)

model = KNeighborsClassifier(n_neighbors=5)  # k=5 is a common starting point
model.fit(X_train, y_train)

print(model.score(X_test, y_test))
