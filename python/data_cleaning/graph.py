import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np

# --- Matplotlib basics ---
x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.plot(x, y)  # line plot
plt.scatter(x, y)  # scatter plot
plt.bar(["A", "B", "C"], [1, 2, 3])  # bar chart
plt.hist(np.random.randn(1000), bins=30)  # histogram

# anatomy of a plot
plt.title("My Plot")
plt.xlabel("X axis")
plt.ylabel("Y axis")
plt.legend(["sin(x)"])
plt.tight_layout()  # fixes clipping/overlap
plt.savefig("plot.png", dpi=150)  # save before show()
plt.show()  # call last, clears the figure

# --- Subplots ---
fig, axes = plt.subplots(1, 2, figsize=(10, 4))  # 1 row, 2 cols
axes[0].plot(x, np.sin(x))
axes[1].plot(x, np.cos(x))
plt.tight_layout()
plt.show()

# --- Seaborn basics ---
# seaborn works best with dataframes
df = pd.DataFrame(
    {
        "age": np.random.randint(20, 60, 100),
        "score": np.random.rand(100) * 100,
        "grade": np.random.choice(["A", "B", "C"], 100),
    }
)

sns.set_theme(style="darkgrid")  # global theme, call once at top

sns.histplot(df["score"], bins=20)  # distribution
sns.boxplot(x="grade", y="score", data=df)  # spread per category
sns.scatterplot(x="age", y="score", hue="grade", data=df)  # hue colors by category
sns.heatmap(
    df.corr(numeric_only=True), annot=True, cmap="coolwarm"
)  # correlation matrix
sns.pairplot(df, hue="grade")  # scatterplot matrix, heavy but useful for EDA

plt.show()
