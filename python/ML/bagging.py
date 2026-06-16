from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification
import numpy as np

X, y = make_classification(n_samples=500, n_features=10, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier(
    n_estimators=100,  # number of trees, more = better but slower
    max_depth=None,  # None = grow until pure, set a value to prevent overfitting
    max_features="sqrt",  # features considered per split, sqrt(n) is standard for classification
    random_state=42,
    n_jobs=-1,  # use all cores
)
model.fit(X_train, y_train)

print(model.score(X_test, y_test))
print("Feature importances:", model.feature_importances_)
# sort to see which features matter most
indices = np.argsort(model.feature_importances_)[::-1]
