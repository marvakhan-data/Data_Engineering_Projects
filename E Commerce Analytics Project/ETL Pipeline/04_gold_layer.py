
from pyspark import pipelines as dp

from pyspark.sql.functions import (
    col,
    sum,
    count,
    avg,
    round,
    dense_rank
)

from pyspark.sql.window import Window


# ============================================================
# CODE 4: DELIVERED ORDERS
# Target: gold_delivered_orders
# ============================================================

def read_silver():

    return spark.readStream.table(
        "silver_orders"
    )


def get_delivered_orders(df):

    return df.filter(
        col("order_status") == "Delivered"
    )


@dp.table(
    name="gold_delivered_orders",
    comment="Delivered e-commerce orders prepared for Gold analytics"
)
def gold_delivered_orders():

    silver_df = read_silver()

    delivered_df = get_delivered_orders(silver_df)

    return delivered_df


# ============================================================
# CODE 5: CITY-WISE SALES
# Target: gold_city_sales
# ============================================================

@dp.materialized_view(
    name="gold_city_sales",
    comment="City-wise delivered orders and sales performance"
)
def gold_city_sales():

    delivered_df = spark.read.table(
        "gold_delivered_orders"
    )

    city_sales_df = (
        delivered_df
        .groupBy("city")
        .agg(
            count("*").alias("total_delivered_orders"),
            round(avg("order_amount"), 2).alias("average_order_value"),
            sum("order_amount").alias("total_revenue")
        )
    )

    ranking_window = Window.orderBy(
        col("total_revenue").desc()
    )

    return city_sales_df.select(
        "*",
        dense_rank().over(ranking_window).alias("revenue_rank")
    )


# ============================================================
# CODE 6: CATEGORY-WISE SALES
# Target: gold_category_sales
# ============================================================

@dp.materialized_view(
    name="gold_category_sales",
    comment="Category-wise delivered sales and product performance"
)
def gold_category_sales():

    delivered_df = spark.read.table(
        "gold_delivered_orders"
    )

    category_sales_df = (
        delivered_df
        .groupBy("category")
        .agg(
            count("*").alias("total_delivered_orders"),
            sum("quantity").alias("total_units_sold"),
            sum("order_amount").alias("total_revenue"),
            round(avg("order_amount"), 2).alias("average_order_value")
        )
    )

    ranking_window = Window.orderBy(
        col("total_revenue").desc()
    )

    return category_sales_df.select(
        "*",
        dense_rank().over(ranking_window).alias("revenue_rank")
    )


# ============================================================
# CODE 7: PRODUCT-WISE SALES
# Target: gold_product_sales
# ============================================================

@dp.materialized_view(
    name="gold_product_sales",
    comment="Product-wise delivered sales and product performance"
)
def gold_product_sales():

    delivered_df = spark.read.table(
        "gold_delivered_orders"
    )

    product_sales_df = (
        delivered_df
        .groupBy("product_name")
        .agg(
            count("*").alias("total_order_records"),
            sum("quantity").alias("total_units_sold"),
            sum("order_amount").alias("total_revenue"),
            round(
                sum("order_amount") / sum("quantity"), 2
            ).alias("average_selling_price")
        )
    )

    ranking_window = Window.orderBy(
        col("total_revenue").desc()
    )

    return product_sales_df.withColumn(
        "revenue_rank",
        dense_rank().over(ranking_window)
    )


# ============================================================
# CODE 8: PAYMENT ANALYSIS
# Target: gold_payment_analysis
# ============================================================

@dp.materialized_view(
    name="gold_payment_analysis",
    comment="Payment mode-wise delivered orders and revenue analysis"
)
def gold_payment_analysis():

    delivered_df = spark.read.table(
        "gold_delivered_orders"
    )

    payment_df = (
        delivered_df
        .groupBy("payment_mode")
        .agg(
            count("*").alias("total_delivered_orders"),
            sum("order_amount").alias("total_revenue"),
            round(
                sum("order_amount") / count("*"), 2
            ).alias("average_transaction_value")
        )
    )

    ranking_window = Window.orderBy(
        col("total_revenue").desc()
    )

    return payment_df.withColumn(
        "revenue_rank",
        dense_rank().over(ranking_window)
    )

# ============================================================
# CODE 9: ORDER SUMMARY
# Target: gold_order_summary
# ============================================================

@dp.materialized_view(
    name="gold_order_summary",
    comment="Order lifecycle and status distribution across all valid Silver records"
)
def gold_order_summary():

    silver_df = spark.read.table(
        "silver_orders"
    )

    order_summary_df = (
        silver_df
        .groupBy("order_status")
        .agg(
            count("*").alias("total_order_records"),
            sum("quantity").alias("total_units"),
            sum("order_amount").alias("total_order_amount")
        )
    )

    return order_summary_df


# ============================================================
# CODE 10: OVERALL SALES SUMMARY
# Target: gold_sales_summary
# ============================================================

@dp.materialized_view(
    name="gold_sales_summary",
    comment="Overall delivered sales KPIs and business summary"
)
def gold_sales_summary():

    delivered_df = spark.read.table(
        "gold_delivered_orders"
    )

    sales_summary_df = (
        delivered_df
        .agg(
            count("*").alias("total_delivered_order_records"),
            sum("quantity").alias("total_units_sold"),
            sum("order_amount").alias("total_revenue"),
            round(avg("order_amount"), 2).alias("average_order_value")
        )
    )

    return sales_summary_df
