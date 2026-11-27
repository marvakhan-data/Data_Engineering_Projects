# E-Commerce Pipeline — Data Quality & Reconciliation Summary

After going through the full pipeline codebase in `Ecommerence_ETL_SDP` and cross-checking it with our Databricks dashboard, I put together this summary of how our data quality rules work, how the numbers reconcile across layers, and a couple of remaining edge cases to keep on our radar.

## 1. How Data Quality is Handled Across the Pipeline

### Bronze Layer (`01_bronze_layer.py` → `bronze_orders_sdp`)
* **Raw Preservation:** Auto Loader reads incoming CSV files from `/Volumes/ecommerce_sdp/ecommerce_data/landing` with `inferColumnTypes` turned off, keeping every column as a raw `STRING`. That way, malformed dates or numbers never get dropped or corrupted during ingestion.
* **Lineage Metadata:** Every record is tagged with `ingestion_timestamp` and `source_file_name` (`_metadata.file_path`) so we can always trace any row back to its exact source file.

### Silver Layer (`02_silver_layer.py` & `03_silver_validation.py`)
* **Cleaning & Standardization (`silver_orders_cleaned`):** We trim leading/trailing spaces, collapse extra internal whitespace into single spaces (`regexp_replace(..., r"\s+", " ")`), and standardize casing—applying `initcap` to `customer_name`, `city`, `product_name`, `category`, and `order_status`, while converting `payment_mode` to `UPPER`.
* **Safe Type Casting (`silver_orders_typed`):** Blank strings across all 11 business columns are converted to `NULL`. From there, we use `try_to_timestamp` (supporting both `dd/MM/yyyy` and `yyyy-MM-dd`) for `order_date` and `try_cast` for `quantity` (`INT`) and `unit_price` (`DECIMAL(12,2)`), before calculating `order_amount = quantity * unit_price`.
* **Validation & Quarantine (`silver_orders` vs. `silver_orders_rejected`):** In `03_silver_validation.py`, every typed record is evaluated against six business rules (**R1–R6**):
  * **R1:** `order_id` must not be `NULL`.
  * **R2:** `order_date` must parse into a valid date.
  * **R3:** `quantity` must be strictly greater than `0`.
  * **R4:** `unit_price` must be strictly greater than `0`.
  * **R5:** `customer_id`, `product_name`, `category`, `city`, and `payment_mode` must all be non-null (`customer_name` is allowed to be blank).
  * **R6:** `order_status` must be one of `Delivered`, `Shipped`, `Pending`, `Cancelled`, or `Returned`.
  * Any row failing one or more rules is routed to `silver_orders_rejected` with a semicolon-delimited `rejection_reason` column explaining every rule it broke.

### Gold Layer (`04_gold_layer.py`)
* **Revenue Scope Isolation:** `gold_delivered_orders` filters `silver_orders` strictly to `order_status == "Delivered"`. This guarantees that `Cancelled`, `Returned`, `Pending`, and `Shipped` orders never inflate our revenue metrics, while `gold_order_summary` still reads all valid Silver records so we retain full funnel visibility.

## 2. Reconciliation Framework & Results

Using the checks built into `bronze_validation.py` and `gold_validation.py`, here is how our numbers tie out from raw files to the dashboard:

1. **Source-to-Bronze Count Reconciliation:**
   * `bronze_validation.py` compares the total row count in `ecommerce_sdp.default.bronze_orders_sdp` directly against the raw CSV line count in `/Volumes/ecommerce_sdp/ecommerce_data/landing/ecommerce_orders.csv` (minus the header row) to confirm zero dropped records during ingestion.

2. **Bronze-to-Silver Record Accounting:**
   * `gold_validation.py` verifies complete record conservation across the Silver split:
     $$\text{unaccounted\_records} = \text{bronze\_count} - \text{silver\_valid\_count} - \text{silver\_rejected\_count} = 0$$
   * Every single ingested row is accounted for in either `silver_orders` or `silver_orders_rejected`.

3. **Gold Cross-Table Revenue & KPI Reconciliation:**
   * `gold_validation.py` checks that `sum(total_revenue)` across `gold_city_sales`, `gold_category_sales`, `gold_product_sales`, and `gold_payment_analysis` all equal the baseline `sum(order_amount)` in `gold_delivered_orders` (and `gold_sales_summary`).
   * On the live dashboard, our headline delivered revenue of **$\$5.87\text{M}$** (`1.2k` delivered order records, `3.65k` units sold, and `$\$4.87\text{k}$` average order value) reconciles across City (`$\$5,866,998.82$`), Category (`$\$5,866,998.81$`), and Payment Mode (`$\$5,866,998.80$`), differing only by a couple of cents due to display rounding.
   * `gold_validation.py` also verifies that zero `NULL` values exist in any Gold grouping columns (`city`, `category`, `product_name`, `payment_mode`), ensuring no revenue is bucketed under missing dimensions.

## 3. Observations & Next Steps

* **Code Fixes Already Confirmed in Production:** Earlier documentation drafts had placeholder/buggy aggregations in Gold (like summing `unit_price` in city sales or `order_id` in category sales, and reading from `silver_orders_cleaned`). Reviewing `04_gold_layer.py` confirms all of those were properly fixed—everything reads from `silver_orders` and aggregates `order_amount`.
* **Duplicate Order Lines (`ORD01969`):** In `02_silver_layer.py` and `silver_validation.py`, deduplication is still intentionally left out pending business confirmation on the true table grain. Because of this, duplicate records like `ORD01969` (Customer 473, Keyboard, Qty 4, `$\$4,607.36$` on `2025-12-28`) appear twice in `gold_delivered_orders`. Once we confirm whether `(order_id, product_name)` is our unique grain, adding `.dropDuplicates(["order_id", "product_name"])` in Silver will prevent double-counting.
* **Order Record vs. Distinct Order Count:** Right now, our Gold tables use `count("*")` (`total_delivered_orders`), which counts delivered order *records*. As noted in `gold_validation.py`, if multi-item orders share the same `order_id`, we should add `countDistinct("order_id")` alongside the line-item count so stakeholders can distinguish unique orders from order lines.