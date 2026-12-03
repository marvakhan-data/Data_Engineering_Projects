# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# DBTITLE 1,Cross-layer row count and reconciliation checks
from pyspark.sql import functions as F

# 1. Row count check across Bronze, Silver (Valid & Rejected), and Gold (Section 10.3)
tables = [
    "bronze_machines",
    "bronze_production",
    "bronze_quality_inspections",
    "bronze_machine_downtime",
    "silver_machines",
    "silver_production",
    "silver_quality_inspections",
    "silver_machine_downtime",
    "silver_machines_rejected",
    "silver_production_rejected",
    "silver_quality_inspections_rejected",
    "silver_machine_downtime_rejected",
    "gold_daily_production",
    "gold_machine_performance",
    "gold_quality_analysis",
    "gold_downtime_analysis"
]

for table_name in tables:
    full_table_name = f"manufacturing.manufacturing_schema.{table_name}"
    df = spark.table(full_table_name)
    print(f"{table_name:<38} Rows: {df.count()}")

# 2. Silver Reconciliation Check: Bronze = Valid + Rejected (Section 7.5)
print("\n--- SILVER RECONCILIATION ---")
for name in ["machines", "production", "quality_inspections", "machine_downtime"]:
    b = spark.table(f"manufacturing.manufacturing_schema.bronze_{name}").count()
    v = spark.table(f"manufacturing.manufacturing_schema.silver_{name}").count()
    r = spark.table(f"manufacturing.manufacturing_schema.silver_{name}_rejected").count()
    print(f"{name:<22} Bronze={b} | Valid={v} | Rejected={r} | Match={b == v + r}")

# 3. Gold Reconciliation Check (Section 8.4)
print("\n--- GOLD RECONCILIATION ---")
s_prod = spark.table("manufacturing.manufacturing_schema.silver_production").agg(F.sum("units_produced")).collect()[0][0]
g_prod = spark.table("manufacturing.manufacturing_schema.gold_daily_production").agg(F.sum("total_units_produced")).collect()[0][0]
print(f"Production Units -> Silver: {s_prod}, Gold: {g_prod}")

s_def = spark.table("manufacturing.manufacturing_schema.silver_quality_inspections").agg(F.sum("defective_units")).collect()[0][0]
g_def = spark.table("manufacturing.manufacturing_schema.gold_quality_analysis").agg(F.sum("total_defective_units")).collect()[0][0]
print(f"Defective Units  -> Silver: {s_def}, Gold: {g_def}")