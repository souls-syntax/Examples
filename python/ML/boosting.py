from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=500, n_features=10, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# AdaBoost -- trains weak learners sequentially, each focusing on previous errors
ada = AdaBoostClassifier(
    estimator=DecisionTreeClassifier(max_depth=1),  # stump is the classic weak learner
    n_estimators=100,
    learning_rate=1.0,  # shrinks contribution of each tree, lower = more trees needed
    random_state=42,
)
ada.fit(X_train, y_train)
print("AdaBoost:", ada.score(X_test, y_test))

# GradientBoosting -- generally stronger than AdaBoost, use XGBoost/LightGBM in prod
gb = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.1,  # lower learning rate needs more trees
    max_depth=3,
    random_state=42,
)
gb.fit(X_train, y_train)
print("GradientBoosting:", gb.score(X_test, y_test))
