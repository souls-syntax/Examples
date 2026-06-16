from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import numpy as np

X = np.random.rand(100, 10)  # 10 features

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)  # PCA is variance based, always scale first

# --- Find how many components to keep ---
pca_full = PCA()
pca_full.fit(X_scaled)
plt.plot(np.cumsum(pca_full.explained_variance_ratio_))
plt.xlabel("Number of components")
plt.ylabel("Cumulative explained variance")
plt.show()  # pick n where curve flattens, usually 90-95% variance

# --- Apply PCA ---
pca = PCA(n_components=3)  # keep top 3 components
X_reduced = pca.fit_transform(X_scaled)

print("Original shape:", X.shape)
print("Reduced shape:", X_reduced.shape)
print("Explained variance:", pca.explained_variance_ratio_)
