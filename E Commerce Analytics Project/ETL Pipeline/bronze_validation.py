# Databricks notebook source
# DBTITLE 1,Read Bronze Table
bronze_df = spark.read.table(
    "ecommerce_sdp.default.bronze_orders_sdp"
)

# COMMAND ----------

# DBTITLE 1,Validate Bronze vs Source Counts
# Count records in the source CSV files
source_df = (
    spark.read
    .format("csv")
    .option("header", "true")
    .load("/Volumes/ecommerce_sdp/ecommerce_data/landing")
)

source_count = source_df.count()

# Count records in the Bronze table
bronze_df = spark.read.table(
    "ecommerce_sdp.default.bronze_orders_sdp"
)

bronze_count = bronze_df.count()

print("Source CSV Records:", source_count)
print("Bronze Table Records:", bronze_count)

# Compare record counts
if source_count == bronze_count:
    print("Validation Passed: Source and Bronze record counts match.")
else:
    print("Validation Failed: Source and Bronze record counts do not match.")

# COMMAND ----------

