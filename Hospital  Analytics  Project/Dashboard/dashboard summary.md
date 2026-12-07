# Hospital Patient Flow & Billing Analytics – Dashboard Summary

I built this 3-page dashboard in Databricks AI/BI using the Gold tables (`gold_appointment_performance`, `gold_doctor_workload`, `gold_bed_utilization`, and `gold_billing_summary`). It tracks outpatient visits, doctor workload, bed usage, and billing across our three branches (Pune, Mumbai, and Bengaluru) from January to June 2026.

## 1. Appointment Experience

![Appointment](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/Hospital%20%20Analytics%20%20Project/images/appointment.png)


* **Total Appointments:** 2,958 (shown as 2.96k)
* **Completed Appointments:** 2,347 (shown as 2.35k)
* **No-Show Rate:** 10.31%
* **Average Wait Time:** 18.45 minutes

**What I found:**
* **Wait Times by Branch:** Mumbai has the longest patient wait time at around 24 minutes, while Pune and Bengaluru are much faster at about 15.7 minutes.
* **No-Shows by Department:** Dermatology has the highest no-show rate, followed by Orthopedics and Gynecology. ENT has the lowest no-show rate.
* **Visit Status:** Around 79% of appointments were completed, while no-shows and cancellations made up about 10% each.

## 2. Doctors and Bed Use

![Doctors](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/Hospital%20%20Analytics%20%20Project/images/doctors.png)



* **Total Doctors:** 36
* **Average Consultation Time:** 24.72 minutes
* **Total Admissions:** 676
* **Average Length of Stay:** 84.88 hours

**What I found:**
* **Doctor Workload:** Dr. Aarav Nair handled the highest number of appointments (around 160), while most other doctors handled between 75 and 95 appointments.
* **Completion Rate:** All departments performed well, with appointment completion rates staying steady around 77% to 82%.
* **Ward Usage & Stay Hours:** General and Surgical wards had the most admissions, while ICU (147.4 hours) and Surgical (110.4 hours) patients stayed the longest.

## 3. Billing and Collections

![billing](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/Hospital%20%20Analytics%20%20Project/images/billing.png)



* **Total Billed:** $42.39M ($42,389,839.91)
* **Insurance Covered:** $25.17M ($25,174,987.62)
* **Patient Paid:** $12.70M ($12,702,556.98)
* **Outstanding Amount:** $4.51M ($4,512,295.31)
* **Collection Rate:** 89.36%

**What I found:**
* **Billing by Type:** Inpatient admissions brought in most of the billing (around $39.6M) compared to outpatient consultations (around $2.8M).
* **Collection by Insurance:** Corporate insurance had the best collection rate (96.73%), followed by Government (92.47%) and Private (91.72%). Self-pay had the lowest collection rate (72.89%).
* **Pending Bills by Branch:** Pune had the highest unpaid balance (around $1.6M), followed closely by Bengaluru and Mumbai (around $1.45M each).
