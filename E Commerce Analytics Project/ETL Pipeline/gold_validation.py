# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# DBTITLE 1,Gold validation

# 1. Delivered Orders
delivered_df = spark.read.table(
    "ecommerce_sdp.default.gold_delivered_orders"
)
display(delivered_df)


# 2. City Sales
city_df = spark.read.table(
    "ecommerce_sdp.default.gold_city_sales"
)
display(city_df.orderBy("revenue_rank"))


# 3. Category Sales
category_df = spark.read.table(
    "ecommerce_sdp.default.gold_category_sales"
)
display(category_df.orderBy("revenue_rank"))


# 4. Product Sales
product_df = spark.read.table(
    "ecommerce_sdp.default.gold_product_sales"
)
display(product_df.orderBy("revenue_rank"))


# 5. Payment Analysis
payment_df = spark.read.table(
    "ecommerce_sdp.default.gold_payment_analysis"
)
display(payment_df.orderBy("revenue_rank"))


# 6. Order Summary
order_summary_df = spark.read.table(
    "ecommerce_sdp.default.gold_order_summary"
)
display(order_summary_df)


# 7. Sales Summary
sales_summary_df = spark.read.table(
    "ecommerce_sdp.default.gold_sales_summary"
)
display(sales_summary_df)


# COMMAND ----------

# DBTITLE 1,Reconciliation
## Revenue Reconciliation:
from pyspark.sql.functions import sum, col, trim, when, count

# Read Gold tables
delivered_df = spark.read.table(
    "ecommerce_sdp.default.gold_delivered_orders"
)

city_df = spark.read.table(
    "ecommerce_sdp.default.gold_city_sales"
)

category_df = spark.read.table(
    "ecommerce_sdp.default.gold_category_sales"
)

product_df = spark.read.table(
    "ecommerce_sdp.default.gold_product_sales"
)

payment_df = spark.read.table(
    "ecommerce_sdp.default.gold_payment_analysis"
)


# Calculate total delivered revenue
# Cast to double so all revenue values share one type (Decimal vs double
# mixing breaks createDataFrame type inference)
delivered_revenue = delivered_df.agg(
    sum("order_amount").cast("double").alias("total")
).first()["total"]


# Calculate revenue from each Gold aggregation
city_revenue = city_df.agg(
    sum("total_revenue").cast("double").alias("total")
).first()["total"]

category_revenue = category_df.agg(
    sum("total_revenue").cast("double").alias("total")
).first()["total"]

product_revenue = product_df.agg(
    sum("total_revenue").cast("double").alias("total")
).first()["total"]

payment_revenue = payment_df.agg(
    sum("total_revenue").cast("double").alias("total")
).first()["total"]


# Display reconciliation results
reconciliation_data = [
    ("Delivered Orders", delivered_revenue),
    ("City Sales", city_revenue),
    ("Category Sales", category_revenue),
    ("Product Sales", product_revenue),
    ("Payment Analysis", payment_revenue)
]

reconciliation_df = spark.createDataFrame(
    reconciliation_data,
    ["gold_table", "total_revenue"]
)

display(reconciliation_df)


# COMMAND ----------

# DBTITLE 1,Check missing grouping dimensions

# Check missing grouping dimensions in delivered orders

missing_dimensions = delivered_df.agg(
    count(
        when(
            col("city").isNull() | (trim(col("city")) == ""),
            1
        )
    ).alias("missing_city"),

    count(
        when(
            col("category").isNull() | (trim(col("category")) == ""),
            1
        )
    ).alias("missing_category"),

    count(
        when(
            col("product_name").isNull() | (trim(col("product_name")) == ""),
            1
        )
    ).alias("missing_product"),

    count(
        when(
            col("payment_mode").isNull() | (trim(col("payment_mode")) == ""),
            1
        )
    ).alias("missing_payment_mode")
)

display(missing_dimensions)


# COMMAND ----------

# DBTITLE 1,total records and non null amounts

from pyspark.sql.functions import count, sum, col

delivered_df = spark.read.table(
    "ecommerce_sdp.default.gold_delivered_orders"
)

display(
    delivered_df.agg(
        count("*").alias("total_records"),
        sum("order_amount").alias("total_revenue"),
        count("order_amount").alias("non_null_amounts")
    )
)


# COMMAND ----------

# DBTITLE 1,bronze to silver reconciliation

# ==========================================
# BRONZE TO SILVER RECONCILIATION
# ==========================================

# Read Bronze, valid Silver and rejected Silver tables

bronze_df = spark.read.table(
    "ecommerce_sdp.default.bronze_orders_sdp"
)

silver_df = spark.read.table(
    "ecommerce_sdp.default.silver_orders"
)

rejected_df = spark.read.table(
    "ecommerce_sdp.default.silver_orders_rejected"
)


# Calculate record counts

bronze_count = bronze_df.count()

valid_count = silver_df.count()

rejected_count = rejected_df.count()


# Calculate records not accounted for yet
# This is a reconciliation difference, not proof of duplicates.

unaccounted_records = (
    bronze_count - valid_count - rejected_count
)


# Display reconciliation results

reconciliation_result = [
    ("Bronze Records", bronze_count),
    ("Valid Silver Records", valid_count),
    ("Rejected Silver Records", rejected_count),
    ("Unaccounted Records", unaccounted_records)
]

reconciliation_df = spark.createDataFrame(
    reconciliation_result,
    ["record_type", "record_count"]
)

display(reconciliation_df)


# Check reconciliation status

if unaccounted_records == 0:
    print("Bronze-to-Silver record counts reconcile.")
else:
    print("Bronze-to-Silver reconciliation difference found.")
