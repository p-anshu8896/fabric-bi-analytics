# dim product
dim_product = spark.table(
    "silver_product_clean"
)

dim_product.write.mode("overwrite") \
    .saveAsTable("gold_dim_product")