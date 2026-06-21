# creating silver layer for cleaning data and transforming it into a clean data
from pyspark.sql import SparkSession

sales = spark.table("bronze_sales_raw")

opportunity_clean = (
    sales.select(
        col("Unique Opportunity ID (18 digits)").alias("opportunity_id"),
        col("Opportunity Name"),
        col("Opportunity Stage")
        col("Opportunity Created Date"),
        col("Opportunity Description"),
        col("Opportunity Owner: Full Name").alias("OpportunityOwner"),
        col("Region"),
        col("Zone"),
        col("Owner Branch")
    )
    .dropDuplicates(["OpportunityID"])
)