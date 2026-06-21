# dim project
dim_projct = spark.table(
    "silver_project_clean"
)

dim_project.write.mode("overwrite") \
    .saveAsTable("gold_dim_project")
