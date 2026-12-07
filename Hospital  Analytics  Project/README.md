# Hospital Patient Flow & Billing Analytics

This is an end-to-end data engineering project I built on Databricks using PySpark, Delta Lake, Lakeflow Spark Declarative Pipelines (SDP), Databricks Workflows, and AI/BI Dashboards.

I wanted to solve a common reporting problem for a multi-branch hospital group (Pune, Mumbai, and Bengaluru) where patient, appointment, bed admission, and billing records live in separate CSV files. My pipeline ingests these raw files (covering January to June 2026), cleans and validates every row, separates out bad records, and builds clean analytics tables for a 3-page dashboard.

## Pipeline Architecture

I structured the project using the **Medallion Architecture** (Bronze, Silver, and Gold):

![Pipeline Structure](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/Hospital%20%20Analytics%20%20Project/images/pipeline.png)


* **Landing Zone:** Uploaded the four raw CSV files (`patients.csv`, `appointments.csv`, `admissions.csv`, and `billing.csv`) into a Unity Catalog Volume (`/Volumes/healthcare/healthcare_schema/landing/`).
* **Bronze Layer (`Bronze.py`):** Used Auto Loader (`cloudFiles`) to ingest the raw CSVs as strings without changing any source values, while adding `ingestion_timestamp` and `source_file_name`.
* **Silver Layer (`Silver.py`):** Cleaned extra spaces, standardized text casing, safely parsed dates, timestamps, and numbers, and checked for duplicate IDs and rule violations. Good rows go into `silver_*` tables, and bad rows go into `silver_*_rejected` tables with the exact reason they failed.
* **Gold Layer (`Gold.py`):** Built four aggregated tables (`gold_appointment_performance`, `gold_doctor_workload`, `gold_bed_utilization`, and `gold_billing_summary`) to power the dashboard.

## Project Files

```text
├── 01_source_data_profiling.py   # Explored raw CSV schemas, row counts, and nulls
├── 01_bronze.py                  # Auto Loader ingestion into Bronze streaming tables
├── 02_silver.py                  # Data cleaning, validation rules, and valid/rejected split
├── 03_gold.py                    # Gold materialized views for hospital KPIs
├── healthcare_validation.py      # Script to verify row counts across all layers
└── README.md                     # Project overview and notes
```

## Data Quality & Reconciliation

To make sure nothing got lost or duplicated, I reconciled the counts across every layer (`Bronze = Valid + Rejected`):

| Dataset | Bronze Rows | Valid Silver | Rejected Silver | What I Checked |
| :--- | :--- | :--- | :--- | :--- |
| **Patients** | 606 | 580 | 26 | Duplicate IDs, blank names, invalid gender/insurance, future birth dates |
| **Appointments** | 3,008 | 2,958 | 50 | Duplicate IDs, missing branch/patient IDs, check-in/consultation time order |
| **Admissions** | 704 | 676 | 28 | Duplicate IDs, missing bed IDs, invalid ward types or discharge timestamps |
| **Billing** | 2,800 | 2,757 | 43 | Duplicate IDs, negative amounts, payment status mismatches |

## What I Found in the Dashboard

I created a 3-page **Databricks AI/BI Dashboard** connected to the Gold tables:

1. **Appointment Experience:**
   * Out of **2,958** valid appointments, **2,347** were completed, **305** were no-shows (**10.31%** no-show rate), and **306** were cancelled.
   * Patients waited an average of **18.45 minutes** before seeing a doctor, with Mumbai having the longest wait (~24.1 minutes) compared to Pune and Bengaluru (~15.7 minutes).

2. **Doctors and Bed Use:**
   * Tracked **36** doctors with an average consultation time of **24.72 minutes**.
   * Out of **676** valid inpatient admissions, the average length of stay was **84.88 hours** (with ICU stays averaging 147.4 hours).

3. **Billing and Collections:**
   * Total billed amount came to **$42.39M** ($25.17M covered by insurance, $12.70M paid by patients, and $4.51M still pending), giving an overall collection rate of **89.36%**.
   * Corporate insurance had the highest collection rate (**96.73%**), while Self-Pay had the lowest (**72.89%**).

## How I Set It Up & Ran It

1. **Setup:** Created the `healthcare` catalog, `default` and `healthcare_schema` schemas, and `landing` volume in Databricks, then uploaded the 4 CSV files.
2. **Pipeline:** Created a Lakeflow SDP Python pipeline named `Hospital Patient Flow & Billing Analytics` pointing to `healthcare.default` with `01_bronze.py`, `02_silver.py`, and `03_gold.py`.
3. **Workflow:** Built a Databricks Workflow (`healthcare_analytics_workflow`) to run the pipeline first and trigger `healthcare_validation.py` right after it succeeds.
4. **Dashboard:** Connected the four Gold tables to Databricks AI/BI and built the three reporting pages with filters for date, branch, department, doctor, ward, bill type, and insurance type.
