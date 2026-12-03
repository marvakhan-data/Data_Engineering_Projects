from pyspark import pipelines as dp
from pyspark.sql import functions as F
from pyspark.sql.window import Window

SOURCE_PATH = "/Volumes/manufacturing/manufacturing_schema/landing/"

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
        .withColumn("ingestion_timestamp", F.current_timestamp())
        .withColumn("source_file_name", F.col("_metadata.file_path"))
    )

@dp.table(name="bronze_machines")
def bronze_machines():
    return add_bronze_metadata(read_csv("machines.csv"))

@dp.table(name="bronze_production")
def bronze_production():
    return add_bronze_metadata(read_csv("production.csv"))

@dp.table(name="bronze_quality_inspections")
def bronze_quality_inspections():
    return add_bronze_metadata(read_csv("quality_inspections.csv"))

@dp.table(name="bronze_machine_downtime")
def bronze_machine_downtime():
    return add_bronze_metadata(read_csv("machine_downtime.csv"))