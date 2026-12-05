from pyspark import pipelines as dp
from pyspark.sql import functions as F

@dp.materialized_view(name="gold_appointment_performance")
def gold_appointment_performance():
    df = spark.read.table("silver_appointments")

    completed = F.col("appointment_status") == "COMPLETED"

    df = (
        df
        .withColumn(
            "wait_minutes",
            F.when(
                completed,
                (
                    F.unix_timestamp("consultation_start") -
                    F.unix_timestamp("check_in_time")
                ) / 60
            )
        )
        .withColumn(
            "delay_minutes",
            F.when(
                completed,
                (
                    F.unix_timestamp("consultation_start") -
                    F.unix_timestamp("scheduled_time")
                ) / 60
            )
        )
        .withColumn(
            "consultation_minutes",
            F.when(
                completed,
                (
                    F.unix_timestamp("consultation_end") -
                    F.unix_timestamp("consultation_start")
                ) / 60
            )
        )
    )

    result = (
        df
        .groupBy(
            "appointment_date",
            "branch_id",
            "branch_name",
            "department"
        )
        .agg(
            F.count("appointment_id").alias("total_appointments"),
            F.sum(
                F.when(completed, 1).otherwise(0)
            ).alias("completed_appointments"),
            F.sum(
                F.when(F.col("appointment_status") == "NO_SHOW", 1)
                .otherwise(0)
            ).alias("no_show_appointments"),
            F.sum(
                F.when(F.col("appointment_status") == "CANCELLED", 1)
                .otherwise(0)
            ).alias("cancelled_appointments"),
            F.coalesce(
                F.sum("wait_minutes"), F.lit(0.0)
            ).alias("total_wait_minutes"),
            F.coalesce(
                F.sum("delay_minutes"), F.lit(0.0)
            ).alias("total_delay_minutes"),
            F.coalesce(
                F.sum("consultation_minutes"), F.lit(0.0)
            ).alias("total_consultation_minutes")
        )
        .withColumn(
            "avg_wait_minutes",
            F.when(
                F.col("completed_appointments") > 0,
                F.round(
                    F.col("total_wait_minutes") /
                    F.col("completed_appointments"),
                    2
                )
            ).otherwise(0)
        )
        .withColumn(
            "avg_delay_minutes",
            F.when(
                F.col("completed_appointments") > 0,
                F.round(
                    F.col("total_delay_minutes") /
                    F.col("completed_appointments"),
                    2
                )
            ).otherwise(0)
        )
        .withColumn(
            "no_show_rate_percentage",
            F.when(
                F.col("total_appointments") > 0,
                F.round(
                    F.col("no_show_appointments") /
                    F.col("total_appointments") * 100,
                    2
                )
            ).otherwise(0)
        )
    )

    return result

@dp.materialized_view(name="gold_doctor_workload")
def gold_doctor_workload():
    df = spark.read.table("silver_appointments")

    completed = F.col("appointment_status") == "COMPLETED"

    df = df.withColumn(
        "consultation_minutes",
        F.when(
            completed,
            (
                F.unix_timestamp("consultation_end") -
                F.unix_timestamp("consultation_start")
            ) / 60
        )
    )

    result = (
        df
        .groupBy(
            "doctor_id",
            "doctor_name",
            "department",
            "branch_id",
            "branch_name"
        )
        .agg(
            F.count("appointment_id").alias("total_appointments"),
            F.sum(
                F.when(completed, 1).otherwise(0)
            ).alias("completed_appointments"),
            F.sum(
                F.when(F.col("appointment_status") == "NO_SHOW", 1)
                .otherwise(0)
            ).alias("no_show_appointments"),
            F.sum(
                F.when(F.col("appointment_status") == "CANCELLED", 1)
                .otherwise(0)
            ).alias("cancelled_appointments"),
            F.countDistinct(
                F.when(completed, F.col("patient_id"))
            ).alias("unique_patients_seen"),
            F.coalesce(
                F.sum("consultation_minutes"), F.lit(0.0)
            ).alias("total_consultation_minutes")
        )
        .withColumn(
            "avg_consultation_minutes",
            F.when(
                F.col("completed_appointments") > 0,
                F.round(
                    F.col("total_consultation_minutes") /
                    F.col("completed_appointments"),
                    2
                )
            ).otherwise(0)
        )
        .withColumn(
            "completion_rate_percentage",
            F.when(
                F.col("total_appointments") > 0,
                F.round(
                    F.col("completed_appointments") /
                    F.col("total_appointments") * 100,
                    2
                )
            ).otherwise(0)
        )
    )

    return result

@dp.materialized_view(name="gold_bed_utilization")
def gold_bed_utilization():
    df = spark.read.table("silver_admissions")

    discharged = F.col("admission_status") == "DISCHARGED"

    df = (
        df
        .withColumn(
            "admission_date",
            F.to_date("admission_time")
        )
        .withColumn(
            "stay_hours",
            F.when(
                discharged,
                (
                    F.unix_timestamp("discharge_time") -
                    F.unix_timestamp("admission_time")
                ) / 3600
            )
        )
    )

    result = (
        df
        .groupBy(
            "admission_date",
            "branch_id",
            "branch_name",
            "ward_type"
        )
        .agg(
            F.count("admission_id").alias("total_admissions"),
            F.countDistinct("bed_id").alias("distinct_beds_used"),
            F.sum(
                F.when(discharged, 1).otherwise(0)
            ).alias("discharged_patients"),
            F.sum(
                F.when(F.col("admission_status") == "ADMITTED", 1)
                .otherwise(0)
            ).alias("currently_admitted"),
            F.coalesce(
                F.sum("stay_hours"), F.lit(0.0)
            ).alias("total_stay_hours")
        )
        .withColumn(
            "avg_length_of_stay_hours",
            F.when(
                F.col("discharged_patients") > 0,
                F.round(
                    F.col("total_stay_hours") /
                    F.col("discharged_patients"),
                    2
                )
            ).otherwise(0)
        )
    )

    return result

@dp.materialized_view(name="gold_billing_summary")
def gold_billing_summary():
    billing = spark.read.table("silver_billing")
    patients = spark.read.table("silver_patients")

    df = billing.join(
        patients.select(
            "patient_id",
            "insurance_type"
        ),
        on="patient_id",
        how="left"
    )

    df = (
        df
        .withColumn(
            "insurance_type",
            F.coalesce(F.col("insurance_type"), F.lit("UNKNOWN"))
        )
        .withColumn(
            "outstanding_amount",
            F.round(
                F.col("total_amount") -
                F.col("insurance_covered") -
                F.col("amount_paid"),
                2
            )
        )
    )

    result = (
        df
        .groupBy(
            "bill_date",
            "branch_id",
            "branch_name",
            "bill_type",
            "insurance_type"
        )
        .agg(
            F.count("bill_id").alias("total_bills"),
            F.round(
                F.sum("total_amount"), 2
            ).alias("total_billed_amount"),
            F.round(
                F.sum("insurance_covered"), 2
            ).alias("total_insurance_covered"),
            F.round(
                F.sum("amount_paid"), 2
            ).alias("total_patient_paid"),
            F.round(
                F.sum("outstanding_amount"), 2
            ).alias("total_outstanding_amount"),
            F.sum(
                F.when(F.col("payment_status") != "PAID", 1)
                .otherwise(0)
            ).alias("unpaid_or_partial_bills")
        )
        .withColumn(
            "collection_rate_percentage",
            F.when(
                F.col("total_billed_amount") > 0,
                F.round(
                    (
                        F.col("total_insurance_covered") +
                        F.col("total_patient_paid")
                    ) /
                    F.col("total_billed_amount") * 100,
                    2
                )
            ).otherwise(0)
        )
    )

    return result