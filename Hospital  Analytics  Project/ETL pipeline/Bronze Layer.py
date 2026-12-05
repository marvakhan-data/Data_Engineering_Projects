from pyspark import pipelines as dp
from pyspark.sql.functions import (
    col,
    current_timestamp
)

SOURCE_PATH = "/Volumes/healthcare/healthcare_schema/landing/"

def read_csv(file_name):
    return (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "csv")
        .option("header", "true")
        .option("cloudFiles.inferColumnTypes", "false")
        .option("pathGlobFilter", file_name)
        .load(SOURCE_PATH)
    )

def add_bronze_metadata(df):
    return (
        df
        .withColumn(
            "ingestion_timestamp",
            current_timestamp()
        )
        .withColumn(
            "source_file_name",
            col("_metadata.file_path")
        )
    )

@dp.table(name="bronze_patients")
def bronze_patients():
    return add_bronze_metadata(
        read_csv("patients.csv")
    )

@dp.table(name="bronze_appointments")
def bronze_appointments():
    return add_bronze_metadata(
        read_csv("appointments.csv")
    )

@dp.table(name="bronze_admissions")
def bronze_admissions():
    return add_bronze_metadata(
        read_csv("admissions.csv")
    )

@dp.table(name="bronze_billing")
def bronze_billing():
    return add_bronze_metadata(
        read_csv("billing.csv")
    )