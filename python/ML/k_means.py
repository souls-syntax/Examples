from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import numpy as np

X = np.random.rand(200, 2)

scaler = StandardScaler()
X = scaler.fit_transform(X)

# --- Elbow method to find optimal k ---
inertias = []
for k in range(1, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X)
    inertias.append(
        km.inertia_
    )  # inertia = sum of squared distances to nearest centroid

plt.plot(range(1, 11), inertias, marker="o")
plt.xlabel("k")
plt.ylabel("Inertia")
plt.show()  # look for the elbow

model = KMeans(n_clusters=3, random_state=42, n_init=10)
labels = model.fit_predict(X)
centers = model.cluster_centers_
