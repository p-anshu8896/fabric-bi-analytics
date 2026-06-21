# Fact Sales
fact_sales = (

    sales

    .select(

        col("Unique Opportunity ID (18 digits)")
        .alias("OpportunityID"),

        col("Project: Unique Project ID (18 Char)")
        .alias("ProjectID"),

        col("Account Id (18 Char)")
        .alias("AccountID"),

        col("Product Code"),

        col("Total Sale Qty"),

        col("Total Sale Value"),

        col("PO Date").alias("InvoiceDate")

    )

)

fact_sales.write.mode("overwrite") \
.saveAsTable("gold_fact_sales")