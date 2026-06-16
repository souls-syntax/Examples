from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=200, n_features=5, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# SVM is also distance based, scale your data
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = SVC(
    kernel="rbf",  # rbf is default and works well for most cases
    # other options: linear, poly, sigmoid
    C=1.0,  # regularization, lower = wider margin but more misclassifications
    gamma="scale",  # how far influence of a single training sample reaches
)
model.fit(X_train, y_train)
print(model.score(X_test, y_test))
