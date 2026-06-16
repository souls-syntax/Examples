import pandas as pd
import numpy as np

# --- Creating DataFrames ---
df = pd.DataFrame(
    {
        "name": ["Alice", "Bob", "Charlie"],
        "age": [25, 30, 35],
        "score": [88.5, 92.0, 78.3],
    }
)

df = pd.read_csv("data.csv")  # from csv
df = pd.read_json("data.json")  # from json
df = pd.read_excel("data.xlsx")  # from excel
df = pd.read_sql("SELECT * FROM users", con=engine)  # from sql

# --- Saving ---
df.to_csv("out.csv", index=False)  # index=False skips writing row numbers
df.to_json("out.json", orient="records")
df.to_excel("out.xlsx", index=False)

# --- Inspection ---
df.head()  # first 5 rows
df.tail()  # last 5 rows
df.shape  # (rows, cols)
df.info()  # dtypes, nulls, memory
df.describe()  # stats summary for numeric cols
df.columns.tolist()  # column names as list
df.dtypes  # dtype of each column

# --- Selecting ---
df["name"]  # single column, returns Series
df[["name", "age"]]  # multiple columns, returns DataFrame
df.loc[0]  # row by label/index
df.loc[0:2, "name":"age"]  # rows and cols by label, inclusive
df.iloc[0]  # row by integer position
df.iloc[0:2, 0:2]  # rows and cols by position, exclusive end
df[df["age"] > 25]  # boolean filtering
df[(df["age"] > 25) & (df["score"] > 80)]  # multiple conditions, use & | not and or

# --- Modifying ---
df["grade"] = df["score"].apply(
    lambda x: "A" if x >= 90 else "B"
)  # new col from existing
df["age"] = df["age"] + 1  # modify existing col
df.rename(columns={"name": "full_name"}, inplace=True)
df.drop(columns=["grade"], inplace=True)
df.drop(index=[0], inplace=True)
df["age"] = df["age"].astype(float)  # cast dtype

# --- Handling nulls ---
df.isnull().sum()  # null count per column
df.dropna()  # drop rows with any null
df.dropna(subset=["age"])  # drop rows where specific col is null
df.fillna(0)  # fill nulls with 0
df["age"].fillna(df["age"].mean())  # fill with column mean

# --- Sorting ---
df.sort_values("age")  # ascending by default
df.sort_values("age", ascending=False)
df.sort_values(["age", "score"], ascending=[True, False])  # multi-col sort

# --- Groupby ---
df.groupby("grade")["score"].mean()  # mean score per grade
df.groupby("grade").agg({"score": "mean", "age": "max"})  # multiple aggs
df.groupby("grade").size()  # count per group

# --- Merging / Joining ---
df1 = pd.DataFrame({"id": [1, 2, 3], "name": ["A", "B", "C"]})
df2 = pd.DataFrame({"id": [1, 2, 4], "score": [90, 85, 78]})

pd.merge(df1, df2, on="id", how="inner")  # only matching ids
pd.merge(df1, df2, on="id", how="left")  # all of df1, nulls where no match in df2
pd.merge(df1, df2, on="id", how="outer")  # all rows from both

pd.concat([df1, df2])  # stack vertically
pd.concat([df1, df2], axis=1)  # stack horizontally

# --- Apply ---
df["score"].apply(lambda x: round(x))  # apply function to each element of a series
df.apply(
    lambda row: row["age"] * 2, axis=1
)  # apply across rows (axis=1) or cols (axis=0)

# --- String ops ---
df["name"].str.lower()
df["name"].str.contains("ali", case=False)
df["name"].str.replace("Alice", "Alicia")
df["name"].str.split(" ").str[0]  # first word

# --- Value counts ---
df["grade"].value_counts()  # frequency of each unique value
df["grade"].nunique()  # number of unique values
df["grade"].unique()  # array of unique values

# --- Index ops ---
df.reset_index(drop=True)  # reset to 0,1,2... drop=True avoids old index becoming a col
df.set_index("id")  # set a col as index
