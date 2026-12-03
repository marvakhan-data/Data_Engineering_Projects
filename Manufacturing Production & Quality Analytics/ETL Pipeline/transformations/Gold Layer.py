from pyspark import pipelines as dp
from pyspark.sql import functions as F

# ---  Daily Production ---
@dp.materialized_view(name="gold_daily_production")
def gold_daily_production():
    production = dp.read("silver_production")
    machines = dp.read("silver_machines")
    df = production.join(
        machines.select("machine_id", "factory_id", "factory_name"),
        on="machine_id",
        how="left"
    )
    return (
        df
        .groupBy(
            "production_date", "factory_id", "factory_name",
            "product_id", "product_name", "product_category"
        )
        .agg(
            F.sum("units_produced").alias("total_units_produced"),
            F.sum("ideal_units").alias("total_ideal_units"),
            F.sum("run_minutes").alias("total_run_minutes"),
            F.sum("downtime_minutes").alias("total_downtime_minutes"),
            F.sum("planned_minutes").alias("total_planned_minutes"),
            F.count("production_id").alias("total_production_runs")
        )
        .withColumn(
            "output_vs_ideal_percentage",
            F.when(
                F.col("total_ideal_units") > 0,
                F.round(F.col("total_units_produced") / F.col("total_ideal_units") * 100, 2)
            ).otherwise(0)
        )
    )

# ---  Machine Performance ---
@dp.materialized_view(name="gold_machine_performance")
def gold_machine_performance():
    production = dp.read("silver_production")
    machines = dp.read("silver_machines")
    df = production.join(machines, on="machine_id", how="left")
    return (
        df
        .groupBy(
            "machine_id", "machine_name", "factory_name",
            "production_line", "machine_type"
        )
        .agg(
            F.sum("units_produced").alias("total_units_produced"),
            F.sum("ideal_units").alias("total_ideal_units"),
            F.sum("run_minutes").alias("total_run_minutes"),
            F.sum("downtime_minutes").alias("total_downtime_minutes"),
            F.count("production_id").alias("total_production_runs")
        )
        .withColumn(
            "machine_performance_percentage",
            F.when(
                F.col("total_ideal_units") > 0,
                F.round(F.col("total_units_produced") / F.col("total_ideal_units") * 100, 2)
            ).otherwise(0)
        )
    )

# ---  Quality Analysis ---
@dp.materialized_view(name="gold_quality_analysis")
def gold_quality_analysis():
    quality = dp.read("silver_quality_inspections")
    production = dp.read("silver_production")
    df = quality.join(
        production.select("production_id", "product_id", "product_name", "product_category"),
        on="production_id",
        how="left"
    )
    return (
        df
        .groupBy(
            "product_id", "product_name", "product_category",
            "defect_type", "inspection_result"
        )
        .agg(
            F.sum("inspected_units").alias("total_inspected_units"),
            F.sum("defective_units").alias("total_defective_units"),
            F.sum("good_units").alias("total_good_units"),
            F.count("inspection_id").alias("total_inspections")
        )
        .withColumn(
            "defect_rate_percentage",
            F.when(
                F.col("total_inspected_units") > 0,
                F.round(F.col("total_defective_units") / F.col("total_inspected_units") * 100, 2)
            ).otherwise(0)
        )
    )

# ---  Downtime Analysis ---
@dp.materialized_view(name="gold_downtime_analysis")
def gold_downtime_analysis():
    downtime = dp.read("silver_machine_downtime")
    machines = dp.read("silver_machines")
    df = downtime.join(
        machines.select("machine_id", "machine_name", "factory_name", "production_line"),
        on="machine_id",
        how="left"
    )
    return (
        df
        .groupBy(
            "machine_id", "machine_name", "factory_name",
            "production_line", "downtime_reason", "maintenance_required"
        )
        .agg(
            F.sum("downtime_minutes").alias("total_downtime_minutes"),
            F.count("downtime_id").alias("total_downtime_events")
        )
    )