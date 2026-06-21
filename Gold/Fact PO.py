# Fact PO
fact_po = (

    sales

    .filter(

        col("PO Date").isNotNull()

    )

    .select(

        col("Unique Opportunity ID (18 digits)")
        .alias("OpportunityID"),

        col("Product Code"),

        col("PO Date"),

        col("Total Sale Qty").alias("POQty"),

        col("Total Sale Value").alias("POValue")

    )

)

fact_po.write.mode("overwrite") \
.saveAsTable("gold_fact_po")