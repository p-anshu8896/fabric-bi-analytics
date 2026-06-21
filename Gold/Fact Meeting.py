# Fact Meeting

activity = spark.table("bronze_activity_raw")

fact_meeting = (
    activity.select(
        "User Name",
        "Event Type",
        "Date",
        "Meeting Purpose",

        col("Unique Account ID 18 Char").alias("AccountID"),
        col("Unique Project ID (18 Char)").alias("ProjectID")
    )
)

fact_meeting.write.mode("overwrte") \
    .saveAsTable("gold_fact_meeting")
