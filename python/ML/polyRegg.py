from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline
import numpy as np

X = np.random.rand(100, 1) * 10
y = 3 * X.squeeze() ** 2 - 2 * X.squeeze() + np.random.randn(100) * 5

# pipeline chains preprocessing and model into one object
model = Pipeline(
    [
        ("poly", PolynomialFeatures(degree=2, include_bias=False)),
        # generates x, x^2 (and cross terms if multiple features)
        ("linear", LinearRegression()),
    ]
)

model.fit(X, y)
y_pred = model.predict(X)
