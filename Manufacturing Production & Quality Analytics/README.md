# Manufacturing Production & Quality Analytics

## Project Overview

This project is about building an end-to-end data engineering pipeline for manufacturing production and quality analytics using Databricks.

The main goal of this project is to process manufacturing data, clean and validate records, identify rejected data, and create meaningful analytics to understand production, machine performance, product quality, and downtime.

I used Medallion Architecture (Bronze, Silver, and Gold) to organize the data and make it ready for reporting and analysis.

## Tools & Technologies

- Databricks
- PySpark
- Python
- SQL
- Delta Lake
- Lakeflow Spark Declarative Pipelines
- Databricks Workflows
- AI/BI Dashboard

## Source Data

This project uses four CSV files:

- `machines.csv`
- `production.csv`
- `quality_inspections.csv`
- `machine_downtime.csv`

## Project Architecture

The project follows Medallion Architecture.


**1. Bronze Layer**
- Ingested four CSV files using Auto Loader.
- Preserved the original source data.
- Added ingestion timestamp and source file name.
- Stored data as Delta streaming tables.

**2. Silver Layer**
- Cleaned and standardized the data.
- Applied data quality validation rules.
- Identified duplicate and invalid records.
- Separated valid and rejected records.

**3. Gold Layer**

Created four analytics tables:

- `gold_daily_production`
- `gold_machine_performance`
- `gold_quality_analysis`
- `gold_downtime_analysis`

These tables provide business-ready information for reporting and analysis.

## Pipeline Structure

The pipeline uses Lakeflow Spark Declarative Pipelines to process data through Bronze, Silver, and Gold layers. Databricks Workflows is used for orchestration and validation.

![Pipeline Structure](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/Manufacturing%20Production%20%26%20Quality%20Analytics/images/pipeline%20structure.png)

## Repository Structure

```text
Manufacturing Production & Quality Analytics/
│
├── Bronze Layer.py
├── Silver Layer.py
├── Gold Layer.py
│
├── images/
│   ├── pipeline_structure.png
│   └── repository_structure.png
│
└── README.md
```





![repository](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/Manufacturing%20Production%20%26%20Quality%20Analytics/images/repository%20structure.png)



## Project Outcome

Through this project, I gained practical experience in building a complete data engineering pipeline using Databricks.

I learned how to ingest raw data, apply data quality rules, transform data using PySpark, build analytics tables, and organize pipeline execution using Databricks Workflows.

This project helped me understand how raw manufacturing data can be transformed into meaningful business insights.
