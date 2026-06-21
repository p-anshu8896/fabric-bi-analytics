# creating silver layer to cleaning the product
product_clean = (
    sales.select(
        "Product Code",
        "Product Name",
        "Product Family"
        "Brand Group: Brand Group Master Name",
        "List Price"
    )
    .dropDuplicates(["Product Code"])
)

product_clean.write.mode("overwrite").saveAsTable(
    "silver_product_clean"
)
