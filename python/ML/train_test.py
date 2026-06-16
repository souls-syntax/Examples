from sklearn.model_selection import train_test_split, KFold, cross_val_score
from sklearn.linear_model import LinearRegression
import numpy as np

X = np.random.rand(100, 5)
y = np.random.rand(100)

# --- Train/test split ---
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
# test_size=0.2 means 80/20 split
# random_state for reproducibility

# --- K-Fold cross validation ---
kf = KFold(n_splits=5, shuffle=True, random_state=42)
model = LinearRegression()

scores = cross_val_score(model, X, y, cv=kf, scoring="r2")
# runs 5 train/test cycles, each with a different fold as test set
print(scores.mean(), scores.std())
