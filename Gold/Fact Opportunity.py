# Grain
#one row = one opportunity


fact_opportunity = (

    sales

    .select(

        col("Unique Opportunity ID (18 digits)").alias(
            "OpportunityID"
        ),

        col("Project: Unique Project ID (18 Char)").alias(
            "ProjectID"
        ),

        col("Account Id (18 Char)").alias(
            "AccountID"
        ),

        col("Opportunity Created Date"),

        col("Projected Quantity"),

        col("Projected Value")

    )

)

fact_opportunity.write.mode("overwrite") \
.saveAsTable("gold_fact_opportunity")