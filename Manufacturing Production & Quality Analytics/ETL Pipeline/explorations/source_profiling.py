# Databricks notebook source
from pyspark.sql.functions import col, count, when, trim

SOURCE_PATH = "/Volumes/manufacturing/manufacturing_schema/landing/"

files = [
    "machines.csv",
    "production.csv",
    "quality_inspections.csv",
    "machine_downtime.csv"
]

for file_name in files:
    print("=" * 70)
    print(f"FILE: {file_name}")
    print("=" * 70)
    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", False)
        .csv(SOURCE_PATH + file_name)
    )
    print("Total Rows:", df.count())
    print("Total Columns:", len(df.columns))
    df.printSchema()
    display(df.limit(5))
    
    missing_values = df.select([
        count(
            when(
                col(c).isNull() | (trim(col(c)) == ""),
                1
            )
        ).alias(c)
        for c in df.columns
    ])
    display(missing_values)