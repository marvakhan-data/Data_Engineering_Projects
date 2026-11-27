
from pyspark import pipelines as dp
from pyspark.sql.functions import col, trim, regexp_replace, initcap, upper, when, coalesce, expr


def read_bronze():
    return spark.readStream.table(
        "bronze_orders_sdp"
    )


def clean_string_columns(df):
    string_columns = [
        "order_id", "customer_id", "customer_name", "city",
        "product_name", "category", "payment_mode", "order_status"
    ]

    for column_name in string_columns:
        df = df.withColumn(
            column_name,
            regexp_replace(trim(col(column_name)), r"\s+", " ")
        )

    return df


def standardize_columns(df):
    return (
        df
        .withColumn("customer_name", initcap(col("customer_name")))
        .withColumn("city", initcap(col("city")))
        .withColumn("product_name", initcap(col("product_name")))
        .withColumn("category", initcap(col("category")))
        .withColumn("payment_mode", upper(col("payment_mode")))
        .withColumn("order_status", initcap(col("order_status")))
    )


@dp.table(
    name="silver_orders_cleaned",
    comment="Cleaned and standardized e-commerce order records"
)
def silver_orders_cleaned():
    df = read_bronze()
    df = clean_string_columns(df)
    df = standardize_columns(df)
    return df

    
## silver_orders_typed


def handle_missing_values(df):
    columns_to_check = [
        "order_id", "order_date", "customer_id", "customer_name",
        "city", "product_name", "category", "quantity",
        "unit_price", "payment_mode", "order_status"
    ]

    for column_name in columns_to_check:
        df = df.withColumn(
            column_name,
            when(trim(col(column_name)) == "", None)
            .otherwise(col(column_name))
        )
    return df


def convert_data_types(df):
    df = df.withColumn(
        "order_date",
        coalesce(
            expr("try_to_timestamp(order_date, 'dd/MM/yyyy')"),
            expr("try_to_timestamp(order_date, 'yyyy-MM-dd')")
        ).cast("date")
    )

    df = df.withColumn(
        "quantity",
        expr("try_cast(quantity AS INT)")
    )

    df = df.withColumn(
        "unit_price",
        expr("try_cast(unit_price AS DECIMAL(12,2))")
    )

    df = df.withColumn(
        "order_amount",
        (
            col("quantity").cast("decimal(12,2)") *
            col("unit_price")
        ).cast("decimal(18,2)")
    )
    return df


@dp.table(
    name="silver_orders_typed",
    comment="Records with blank values normalized and data types converted"
)
def silver_orders_typed():
    df = spark.readStream.table(
        "silver_orders_cleaned"
    )
    df = handle_missing_values(df)
    df = convert_data_types(df)
    return df
