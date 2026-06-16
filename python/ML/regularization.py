from sklearn.linear_model import Ridge, Lasso
from sklearn.model_selection import train_test_split
import numpy as np

X = np.random.rand(100, 10)
y = np.random.rand(100)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Ridge -- L2 regularization, penalizes large coefficients, shrinks them but rarely to zero
ridge = Ridge(
    alpha=1.0
)  # alpha controls regularization strength, higher = more penalty
ridge.fit(X_train, y_train)

# Lasso -- L1 regularization, can shrink coefficients all the way to zero
# effectively does feature selection
lasso = Lasso(alpha=0.1)
lasso.fit(X_train, y_train)

print("Ridge coefs:", ridge.coef_)
print("Lasso coefs:", lasso.coef_)  # notice some will be exactly 0
