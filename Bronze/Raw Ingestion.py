# creating bronze layer for raw data

from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

# Sales data

sales_raw = spark.read.format("csv") \
    .option("header", True) \
    .option("inferSchema", True) \
    .load("/mnt/datalake/raw/sales_data.csv")

# Activity Data
activity_raw = spark.read.format("csv") \
    .option("header", True) \
    .option("inferSchema", True) \
    .load("/mnt/datalake/raw/activity_data.csv")

sales_raw.write.mode("overwrite").saveAsTable("bronze_sales_raw")
activity_raw.write.mode("overwrite").saveAsTable("bronze_activity_raw")