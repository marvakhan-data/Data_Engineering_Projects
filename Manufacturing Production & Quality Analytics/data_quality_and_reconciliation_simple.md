# Data Quality & Reconciliation 




## 1. How data quality works

| Layer | What happens |
|---|---|
| Bronze | Raw copy of the 4 CSV files (all text, nothing changed) |
| Silver | Data is cleaned and checked. Good rows go to **valid** tables, bad rows go to **rejected** tables with a reason |
| Gold | Summary tables built only from valid data |

**Golden rule:** Bronze rows = Valid rows + Rejected rows

---

## 2. What gets rejected

| Source | Rows are rejected when... |
|---|---|
| machines | ID, name or factory is missing; date is invalid; capacity is negative; ID is duplicated |
| production | ID or machine is missing; date or time is invalid; units or minutes are negative; end time is before start time; ID is duplicated |
| quality_inspections | ID is missing; inspected units are 0 or less; defective units are more than inspected; inspected is not defective + good; ID is duplicated |
| machine_downtime | ID or machine is missing; time is invalid; end is before start; minutes are negative; maintenance flag is not yes/no; ID is duplicated |

Duplicates: **all copies** of a duplicated ID are rejected.

---

## 3. Reconciliation checks

**Totals:**

![row count](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/Manufacturing%20Production%20%26%20Quality%20Analytics/images/totals.png)



**rows count:**


![totals](https://github.com/marvakhan-data/Data_Engineering_Projects/blob/main/Manufacturing%20Production%20%26%20Quality%20Analytics/images/alltotal.png)



