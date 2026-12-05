# Data Quality and Reconciliation Summary

In this project, I implemented data quality rules in the Silver layer to catch and separate bad records from the raw Bronze tables before building the Gold analytics tables. Every record from Bronze is either accepted into a valid Silver table (`silver_*`) or sent to a rejected table (`silver_*_rejected`) with the exact reason why it failed.

---

## 1. Data Cleaning and Standardization

Before checking validation rules, I standardized all incoming string data in the Silver layer:
* Trimmed extra leading and trailing spaces from text columns.
* Applied **Title Case** to names (`patient_name`, `city`, `branch_name`, `department`, `doctor_name`).
* Applied **UPPERCASE** to codes and statuses (`gender`, `insurance_type`, `appointment_status`, `admission_status`, `ward_type`, `bed_id`, `bill_type`, `payment_status`).
* Safely converted dates (`yyyy-MM-dd`), timestamps (`yyyy-MM-dd HH:mm:ss`), and amounts (`double`) so invalid formats turn into `null` instead of crashing the pipeline.

---

## 2. Data Quality Rules & Rejections

When a record fails one or more rules, it is marked as `REJECTED` and all failed rule codes are saved in `validation_reason` (separated by semicolons). If a primary key is duplicated, every occurrence of that duplicate key is rejected.

### Patients (`patients.csv`)
* **Rules Checked:** Missing `patient_id` or `patient_name`, invalid `gender` or `insurance_type`, invalid or future `date_of_birth`, invalid `registration_date`, and duplicate `patient_id`.
* **Rejection Breakdown:**
  * `DUPLICATE_PATIENT_ID`: 12 records
  * `INVALID_DATE_OF_BIRTH`: 4 records
  * `MISSING_PATIENT_NAME`: 4 records
  * `INVALID_REGISTRATION_DATE`: 3 records
  * `INVALID_GENDER`: 3 records

### Appointments (`appointments.csv`)
* **Rules Checked:** Missing IDs (`appointment_id`, `patient_id`, `branch_id`, `doctor_id`) or `department`, invalid dates/times, invalid `appointment_status`, invalid visit timestamp order (`check_in_time` <= `consultation_start` < `consultation_end`) for completed visits, and duplicate `appointment_id`.
* **Rejection Breakdown:**
  * `DUPLICATE_APPOINTMENT_ID`: 16 records
  * `INVALID_VISIT_TIMES`: 16 records
  * `MISSING_PATIENT_ID`: 6 records
  * `INVALID_APPOINTMENT_STATUS`: 5 records
  * `INVALID_APPOINTMENT_DATE`: 4 records
  * `MISSING_BRANCH_ID`: 3 records

### Admissions (`admissions.csv`)
* **Rules Checked:** Missing IDs (`admission_id`, `patient_id`, `branch_id`, `bed_id`), invalid `ward_type` or `admission_status`, invalid `admission_time`, invalid `discharge_time` (discharged patients must have a discharge time after admission; admitted patients must have an empty discharge time), and duplicate `admission_id`.
* **Rejection Breakdown:**
  * `INVALID_DISCHARGE_TIME`: 13 records
  * `DUPLICATE_ADMISSION_ID`: 8 records
  * `MISSING_BED_ID`: 4 records
  * `INVALID_WARD_TYPE`: 3 records

### Billing (`billing.csv`)
* **Rules Checked:** Missing IDs (`bill_id`, `patient_id`, `branch_id`), invalid `bill_date`, `bill_type`, or `payment_status`, missing reference ID (`appointment_id` for consultation bills, `admission_id` for admission bills), negative amounts, payments exceeding `total_amount`, mismatch between amounts and `payment_status`, and duplicate `bill_id`.
* **Rejection Breakdown** *(some records failed more than one rule)*:
  * `PAYMENT_STATUS_MISMATCH`: 22 records
  * `AMOUNT_EXCEEDS_TOTAL`: 14 records
  * `DUPLICATE_BILL_ID`: 10 records
  * `INVALID_BILL_REFERENCE`: 8 records
  * `INVALID_TOTAL_AMOUNT`: 6 records
  * `INVALID_BILL_TYPE`: 3 records
  * `INVALID_BILL_DATE`: 3 records

---

## 3. Layer-by-Layer Reconciliation

To confirm that no data was lost or duplicated during processing, I reconciled record counts and totals across Bronze, Silver, and Gold.

### Bronze vs. Silver Reconciliation (`Bronze = Valid + Rejected`)

| Dataset | Bronze Records | Valid Silver Records | Rejected Silver Records | Status |
| :--- | :---: | :---: | :---: | :---: |
| **Patients** | 606 | 580 | 26 | Matched |
| **Appointments** | 3,008 | 2,958 | 50 | Matched |
| **Admissions** | 704 | 676 | 28 | Matched |
| **Billing** | 2,800 | 2,757 | 43 | Matched |

### Silver vs. Gold Reconciliation

* **Appointments:** `silver_appointments` has **2,958** records, and `SUM(total_appointments)` in `gold_appointment_performance` equals **2,958**.
* **Doctors:** `gold_doctor_workload` contains **36** distinct doctor rows.
* **Admissions:** `silver_admissions` has **676** records, and `SUM(total_admissions)` in `gold_bed_utilization` equals **676**.
* **Billing:** `SUM(total_amount)` in `silver_billing` is **$42,389,839.91**, and `SUM(total_billed_amount)` in `gold_billing_summary` equals **$42,389,839.91**.