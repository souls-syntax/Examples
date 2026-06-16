import numpy as np
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import StandardScaler

X = np.random.rand(100, 10)

# --- Numpy full SVD ---
U, S, Vt = np.linalg.svd(X, full_matrices=False)
# X = U @ diag(S) @ Vt
# U: left singular vectors (samples)
# S: singular values (importance of each component)
# Vt: right singular vectors (features)

# reconstruct with top k components
k = 3
X_approx = U[:, :k] @ np.diag(S[:k]) @ Vt[:k, :]

# --- TruncatedSVD (sklearn) -- better for large/sparse matrices, used in NLP ---
svd = TruncatedSVD(n_components=3)
X_reduced = svd.fit_transform(X)
print("Explained variance:", svd.explained_variance_ratio_.sum())
