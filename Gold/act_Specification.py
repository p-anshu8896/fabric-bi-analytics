# one row = one product specified in one opportunity

fact_specification = (

    sales

    .select(

        col("Unique Opportunity ID (18 digits)").alias(
            "OpportunityID"
        ),

        col("Product Code"),

        col("Specification Date"),

        col("Project Scope: Scope Qty").alias(
            "SpecificationQty"
        ),

        (
            col("Project Scope: Scope Qty")
            *
            col("List Price")
        ).alias("SpecificationValue")

    )

)

fact_specification.write.mode("overwrite") \
.saveAsTable("gold_fact_specification")