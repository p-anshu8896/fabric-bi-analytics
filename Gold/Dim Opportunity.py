# creating Dim Opportunity
dim_opportunity = spark.table(
    "silver_opportunity_clean"
)

dim_opportunity.write.mode("overwite") \
    .saveAsTable("gold_dim_opportunity")
