from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import IntegerType, DoubleType
from pyspark.ml.feature import StringIndexer, OneHotEncoder

# --- Session ---
spark = SparkSession.builder.appName("DataCleaning").getOrCreate()
# in prod you'd also set .master("yarn") or .master("spark://host:7077")
# locally it defaults to local[*] which uses all cores

df = spark.read.csv("data.csv", header=True, inferSchema=True)
# inferSchema is convenient but slow on large files
# better to define schema explicitly in prod

# --- Inspect ---
df.printSchema()
df.show(5)
df.describe().show()  # summary stats
df.select([F.count(F.when(F.col(c).isNull(), c)).alias(c) for c in df.columns]).show()
# pyspark has no df.isnull().sum() -- you build it yourself

# --- Duplicates ---
df = df.dropDuplicates()
df = df.dropDuplicates(subset=["email"])

# --- Nulls ---
df = df.dropna()  # drop rows with any null
df = df.dropna(subset=["age", "email"])
df = df.fillna({"age": 0, "city": "Unknown"})  # fill per column with a dict

# fill numeric with median -- pyspark has no built in fillna(median)
median_age = df.approxQuantile("age", [0.5], 0.01)[
    0
]  # 0.01 is relative error, lower = more accurate
df = df.fillna({"age": median_age})

# --- Dtypes ---
df = df.withColumn("age", F.col("age").cast(IntegerType()))
df = df.withColumn("score", F.col("score").cast(DoubleType()))
df = df.withColumn("signup_date", F.to_date(F.col("signup_date"), "yyyy-MM-dd"))

# --- String cleaning ---
df = df.withColumn("email", F.lower(F.trim(F.col("email"))))
df = df.withColumn("name", F.trim(F.col("name")))
df = df.withColumn(
    "phone", F.regexp_replace(F.col("phone"), r"\D", "")
)  # strip non-digits

# --- Column names ---
# pyspark has no bulk rename like pandas -- do it manually or loop
df = df.toDF(*[c.strip().lower().replace(" ", "_") for c in df.columns])

# --- Outliers via IQR ---
Q1, Q3 = df.approxQuantile("score", [0.25, 0.75], 0.01)
IQR = Q3 - Q1
df = df.filter((F.col("score") >= Q1 - 1.5 * IQR) & (F.col("score") <= Q3 + 1.5 * IQR))

# --- Feature engineering ---
df = df.withColumn("signup_year", F.year(F.col("signup_date")))
df = df.withColumn("signup_month", F.month(F.col("signup_date")))
df = df.withColumn(
    "age_group",
    F.when(F.col("age") < 18, "minor")
    .when(F.col("age") < 35, "young")
    .when(F.col("age") < 60, "mid")
    .otherwise("senior"),
)

# --- Encoding ---
# StringIndexer = label encoding, OneHotEncoder = one-hot
indexer = StringIndexer(inputCol="grade", outputCol="grade_index")
df = indexer.fit(df).transform(df)

encoder = OneHotEncoder(inputCol="grade_index", outputCol="grade_encoded")
df = encoder.fit(df).transform(df)

# --- Save ---
df.write.csv("output/", header=True, mode="overwrite")
df.write.parquet(
    "output/", mode="overwrite"
)  # parquet is preferred for large data, columnar format

spark.stop()
