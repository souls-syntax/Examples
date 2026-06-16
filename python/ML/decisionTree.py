from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=200, n_features=5, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = DecisionTreeClassifier(
    max_depth=4,  # cap depth to prevent overfitting
    min_samples_split=10,  # minimum samples needed to split a node
    criterion="gini",  # gini or entropy, gini is faster
)
model.fit(X_train, y_train)

print(model.score(X_test, y_test))
print(export_text(model))  # print the tree structure as text
print("Feature importances:", model.feature_importances_)
