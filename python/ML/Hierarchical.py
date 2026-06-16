from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage
import matplotlib.pyplot as plt
import numpy as np

X = np.random.rand(50, 2)

# --- Dendrogram to visualize cluster merges ---
linked = linkage(X, method="ward")  # ward minimizes variance within clusters
dendrogram(linked)
plt.show()  # cut the tree where the gap is largest

model = AgglomerativeClustering(n_clusters=3, linkage="ward")
labels = model.fit_predict(X)
