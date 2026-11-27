# E-Commerce Sales Data Engineering Pipeline

An end-to-end data engineering pipeline built on Databricks using Lakeflow Spark Declarative Pipelines (SDP) and PySpark.

This project takes daily e-commerce order CSV exports and processes them through a Medallion Architecture (Bronze -> Silver -> Gold) to clean, validate, and aggregate sales data for analytics.

## Architecture Overview

![pipeline](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/E%20Commerce%20Analytics%20Project/images/pipeline_structure.png)

The pipeline reads raw CSV files incrementally from a Unity Catalog landing volume and transforms them across three layers:

1. **Bronze Layer (`01_bronze_layer.py`)**
   * Uses Databricks Auto Loader (`cloudFiles`) to ingest new CSV files incrementally.
   * Keeps all source columns as strings to prevent ingestion failures and appends `ingestion_timestamp` and `source_file_name` metadata.
   * Table: `bronze_orders_sdp`

2. **Silver Layer (`02_silver_layer.py` & `03_silver_validation.py`)**
   * Cleaning (`silver_orders_cleaned`): Trims whitespace, normalizes spacing, and standardizes text casing.
   * Typing (`silver_orders_typed`): Converts blank strings to `NULL`, safely casts `order_date`, `quantity`, and `unit_price` to proper types, and calculates `order_amount`.
   * Validation: Applies business rules (checking for null IDs, valid dates, positive quantities/prices, and valid order statuses) to split records into:
     * `silver_orders` (valid records)
     * `silver_orders_rejected` (invalid records with rejection reasons)

3. **Gold Layer (`04_gold_layer.py`)**
   * Filters for completed sales (`order_status == 'Delivered'`) in `gold_delivered_orders`.
   * Builds materialized views for business reporting and KPIs:
     * `gold_city_sales` - Revenue, order counts, and rankings by city.
     * `gold_category_sales` - Units sold, revenue, and rankings by product category.
     * `gold_product_sales` - Product performance, units sold, and average selling price.
     * `gold_payment_analysis` - Revenue and average transaction value by payment mode.
     * `gold_order_summary` - Order status distribution across all valid Silver records.
     * `gold_sales_summary` - Overall delivered sales KPIs.

## Repository Structure

```
├── 01_bronze_layer.py        # Auto Loader ingestion into Bronze streaming table
├── 02_silver_layer.py        # String cleaning, standardization, and type casting
├── 03_silver_validation.py   # Data quality rules splitting valid vs. rejected orders
├── 04_gold_layer.py          # Delivered orders filtering and Gold materialized views

```

![repository](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/E%20Commerce%20Analytics%20Project/images/repository_structure.png)
## Tech Stack

* Platform: Databricks (Unity Catalog)
* Pipeline Framework: Lakeflow Spark Declarative Pipelines (`pyspark.pipelines`)
* Processing Engine: Apache Spark / PySpark
* Ingestion: Databricks Auto Loader (`cloudFiles`)
* Storage Format: Delta Lake (Streaming Tables & Materialized Views)

## How to Run

1. Upload daily `ecommerce_orders.csv` files into `/Volumes/ecommerce_sdp/ecommerce_data/landing/`.
2. Open the Lakeflow Declarative Pipeline (`Ecommerence_ETL_SDP`) pointing to the four Python files in this repository, targeting `workspace.default`.
3. Start a pipeline update to incrementally ingest and transform the data.
