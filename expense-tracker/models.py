from pyspark.sql import SparkSession

# Initialize a local Spark session using all available Codespace cores
spark = SparkSession.builder \
    .appName("CodespacesTest") \
    .master("local[*]") \
    .getOrCreate()

data = [("Alice", 29), ("Bob", 35), ("Charlie", 41)]
df = spark.createDataFrame(data, ["Name", "Age"])

df.show()
spark.stop()

