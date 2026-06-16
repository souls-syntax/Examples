import pandas as pd
import numpy as np

df = pd.read_csv("data.csv")

# --- Inspect first ---
df.info()  # dtypes and null counts at a glance
df.describe()  # catch weird min/max values
df.isnull().sum()  # null count per column
df.duplicated().sum()  # duplicate row count

# --- Duplicates ---
df.drop_duplicates(inplace=True)
df.drop_duplicates(subset=["email"], inplace=True)  # dedupe on specific col

# --- Nulls ---
df.dropna(inplace=True)  # drop any row with a null, aggressive
df.dropna(subset=["age", "email"], inplace=True)  # only drop if these cols are null
df["age"].fillna(df["age"].median(), inplace=True)  # fill numeric with median
df["city"].fillna("Unknown", inplace=True)  # fill categorical with placeholder
df.ffill(inplace=True)  # forward fill, good for time series
df.bfill(inplace=True)  # backward fill

# --- Dtypes ---
df["age"] = pd.to_numeric(
    df["age"], errors="coerce"
)  # coerce turns bad values into NaN
df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")
df["grade"] = df["grade"].astype("category")  # saves memory on low cardinality cols

# --- String cleaning ---
df["name"] = df["name"].str.strip()  # remove leading/trailing whitespace
df["email"] = df["email"].str.lower().str.strip()
df["phone"] = df["phone"].str.replace(
    r"\D", "", regex=True
)  # strip non-digits from phone
df["city"] = df["city"].str.title()  # Title Case

# --- Column names ---
df.columns = (
    df.columns.str.strip().str.lower().str.replace(" ", "_")
)  # normalize all col names

# --- Outliers ---
# z-score method -- flag rows where any numeric col is more than 3 std devs from mean
from scipy import stats

z_scores = np.abs(stats.zscore(df.select_dtypes(include=np.number)))
df = df[(z_scores < 3).all(axis=1)]

# IQR method -- more robust than z-score for skewed data
Q1 = df["score"].quantile(0.25)
Q3 = df["score"].quantile(0.75)
IQR = Q3 - Q1
df = df[(df["score"] >= Q1 - 1.5 * IQR) & (df["score"] <= Q3 + 1.5 * IQR)]

# --- Feature engineering basics ---
df["age_group"] = pd.cut(
    df["age"], bins=[0, 18, 35, 60, 100], labels=["minor", "young", "mid", "senior"]
)
df["signup_year"] = df["signup_date"].dt.year
df["signup_month"] = df["signup_date"].dt.month

# --- Encoding ---
df = pd.get_dummies(
    df, columns=["grade"], drop_first=True
)  # one-hot, drop_first avoids dummy variable trap
df["grade_encoded"] = df["grade"].map(
    {"A": 2, "B": 1, "C": 0}
)  # manual ordinal encoding

# --- Final check ---
df.isnull().sum()
df.info()
