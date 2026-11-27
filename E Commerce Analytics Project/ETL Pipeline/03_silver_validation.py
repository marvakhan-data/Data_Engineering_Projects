
from pyspark import pipelines as dp
from pyspark.sql.functions import col, trim, when, concat_ws, lit, upper


def validate_silver_orders():

    df = spark.readStream.table(
        "silver_orders_typed"
    )

    rejection_reason = concat_ws(
        "; ",

        when(
            col("order_id").isNull() | (trim(col("order_id")) == ""),
            lit("R1: order_id is NULL or empty")
        ),

        when(
            col("order_date").isNull(),
            lit("R2: Invalid order_date")
        ),

        when(
            col("quantity").isNull() | (col("quantity") <= 0),
            lit("R3: quantity must be greater than zero")
        ),

        when(
            col("unit_price").isNull() | (col("unit_price") <= 0),
            lit("R4: unit_price must be greater than zero")
        ),

        when(
            col("customer_id").isNull() | (trim(col("customer_id")) == ""),
            lit("R5: customer_id is empty")
        ),

        when(
            col("product_name").isNull() | (trim(col("product_name")) == ""),
            lit("R5: product_name is empty")
        ),

        when(
            col("category").isNull() | (trim(col("category")) == ""),
            lit("R5: category is empty")
        ),

        when(
            col("city").isNull() | (trim(col("city")) == ""),
            lit("R5: city is empty")
        ),

        when(
            col("payment_mode").isNull() | (trim(col("payment_mode")) == ""),
            lit("R5: payment_mode is empty")
        ),

        when(
            col("order_status").isNull() |
            (~upper(trim(col("order_status"))).isin(
                "DELIVERED",
                "SHIPPED",
                "PENDING",
                "CANCELLED",
                "RETURNED"
            )),
            lit("R6: Invalid order_status")
        )
    )

    return df.withColumn(
        "rejection_reason",
        rejection_reason
    )


@dp.table(
    name="silver_orders",
    comment="Valid e-commerce orders after applying business validation rules R1 to R6"
)
def silver_orders():

    df = validate_silver_orders()

    return (
        df
        .filter(col("rejection_reason") == "")
        .drop("rejection_reason")
    )


@dp.table(
    name="silver_orders_rejected",
    comment="Rejected e-commerce orders with validation failure reasons"
)
def silver_orders_rejected():

    df = validate_silver_orders()

    return df.filter(col("rejection_reason") != "")
