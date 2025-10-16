from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, sum, count

# Initialize Spark session
spark = SparkSession.builder \
    .appName("In-Memory Data Processing") \
    .master("local[*]") \
    .config("spark.sql.shuffle.partitions", "2") \
    .getOrCreate()

# Load CSV into DataFrame
df = spark.read.csv("../data/sales_data.csv", header=True, inferSchema=True)

# Cache DataFrame in memory
df.cache()

print("Schema of dataset:")
df.printSchema()

print("First 5 rows:")
df.show(5)

# In-Memory Aggregations
print("Average Order Amount:")
df.select(avg("amount")).show()

print("Total Amount by Customer:")
df.groupBy("customer_id").sum("amount").show(5)

print("Number of Orders by Customer:")
df.groupBy("customer_id").count().show(5)

# Using RDD transformations
rdd = df.rdd
total_amount_rdd = rdd.map(lambda row: row['amount']).sum()
print(f"Total sales amount using RDD: {total_amount_rdd}")

# Stop Spark
spark.stop()
