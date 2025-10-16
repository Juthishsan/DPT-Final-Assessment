from pyspark.sql import SparkSession
from pyspark.sql.functions import col, mean, when, count
from pyspark.ml.feature import StandardScaler, VectorAssembler
from pyspark.sql.types import IntegerType, DoubleType

# Step 1: Create Spark Session
spark = SparkSession.builder.appName("DataPreprocessing").getOrCreate()

# Step 2: Read Raw Dataset
df = spark.read.csv("raw_dataset.csv", header=True, inferSchema=True)
print("📂 Original Data:")
df.show()

# Step 3: Handle Missing Values
print("🔍 Missing Value Count:")
df.select([count(when(col(c).isNull(), c)).alias(c) for c in df.columns]).show()

numeric_cols = ['age', 'income', 'feedback_score']
for col_name in numeric_cols:
    mean_value = df.select(mean(col(col_name))).collect()[0][0]
    df = df.na.fill({col_name: mean_value})

# Step 4: Fix Data Type Inconsistencies
df = df.withColumn("age", col("age").cast(IntegerType()))
df = df.withColumn("income", col("income").cast(DoubleType()))
df = df.withColumn("purchases", col("purchases").cast(IntegerType()))
df = df.withColumn("feedback_score", col("feedback_score").cast(DoubleType()))

# Step 5: Remove Duplicates
df = df.dropDuplicates(["customer_id"])
print("✅ After Removing Duplicates:")
df.show()

# Step 6: Normalize / Standardize Numeric Columns
assembler = VectorAssembler(inputCols=["age", "income", "purchases"], outputCol="features_unscaled")
assembled = assembler.transform(df)

scaler = StandardScaler(inputCol="features_unscaled", outputCol="features_scaled", withMean=True, withStd=True)
scaler_model = scaler.fit(assembled)
scaled_df = scaler_model.transform(assembled)

print("✅ After Normalization/Standardization:")
scaled_df.select("customer_id", "features_scaled").show(truncate=False)

# Step 7: Feature Engineering - Create New Feature
scaled_df = scaled_df.withColumn("spending_index", col("income") / (col("purchases") + 1))
scaled_df.select("customer_id", "income", "purchases", "spending_index").show()

# Step 8: Prepare Data for Saving (drop vector columns for CSV compatibility)
final_df = scaled_df.drop("features_unscaled", "features_scaled")

# Step 9: Save the Cleaned Dataset
final_df.write.mode("overwrite").option("header", True).csv("cleaned_dataset")
print("✅ Cleaned dataset saved successfully in 'cleaned_dataset' folder!")

# Step 10: Stop Spark Session
spark.stop()
