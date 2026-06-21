from pyspark.sql.functions import *

project_clean = (
    sales.select(
        col("Project: Unique Projecct ID (18 Char)").alias("ProjectID"),
        col("Project: Project Name").alias("ProjectName"),
        col("Project: Project status").alias("ProjectStatus"),
        col("Project: Lead Source").alias("LeadSource"),
        col("Project: Segment").alias("Segment"),
        col("Project: Sub Segment").alias("SubSegment"),
        col("Project: Project Address (City)").alias("City"),
        col("Project: Project Address (State/Province)").alias("State")
    )
    .dropDuplicates(["ProjectID"])
)
project_clean.write.mode("overWrite").saveAsTable(
    "silver_project_clean"
)