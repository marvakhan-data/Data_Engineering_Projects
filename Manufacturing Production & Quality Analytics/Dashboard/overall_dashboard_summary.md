# Manufacturing Production & Quality Analytics: Overall Dashboard Summary



## 1. Dashboard Overview

| Page | Purpose | Visuals |
|---|---|---|
| Production Overview | Output vs target, trends and mix | 4 KPI tiles, daily trend line, category donut, factory and product bars |
| Machine Performance | Machine and line efficiency | 4 KPI tiles, production by machine, machine performance %, line performance, downtime by machine |
| Quality & Downtime Analysis | Defects and stoppage causes | 4 KPI tiles, defects by product, defect type donut, downtime by reason, machine-wise downtime |

---

## 2. Key Metrics at a Glance

| Metric | Value |
|---|---|
| Total units produced | 629.93k |
| Total ideal units | 716.03k |
| Output vs ideal | 87.98% |
| Total production runs | ~1k |
| Total machines | 12 |
| Total run minutes | 431.93k |
| Total downtime minutes | 18.1k |
| Total inspected units | 629.93k |
| Defective units | 18.57k |
| Good units | 611.35k |
| Defect rate | 2.95% |

---

## 3. Overall Scorecard

| Dimension | Result | Verdict |
|---|---|---|
| Output vs ideal | 87.98% (~86k units short) | Needs improvement |
| Quality (first-pass yield) | 97.05% | Strong |
| Availability | ~96% (downtime ~4%) | Strong |
| Indicative OEE | ~82% (96% x 88% x 97%) | Good, below ~85% benchmark |
| Day-to-day consistency | Daily output ~2k to ~11k units | Weak |

> OEE is an estimate derived from dashboard KPIs, not a value shown on the dashboard.

---

## 4. Page-by-Page Summary

### Production Overview
- Output reached 629.93k units, 87.98% of the 716.03k ideal.
- The daily trend is volatile, with sharp dips and no clear upward or downward direction.
- **Factories:** Nashik ~222k, Pune ~205k, Aurangabad ~203k.
- **Categories:** Electrical largest (~35-38%); Mechanical and Metal Components about 30% each.
- **Products:** Sensor Module ~121k (highest); Hydraulic Valve ~97k (lowest).

![Production Overview](../images/production%20overview.png)


### Machine Performance
- 12 machines logged 431.93k run minutes and 18.1k downtime minutes.
- Machine and line performance is uniform at ~87-89% across all machines and LINE-01 to LINE-06.
- **Top producers:** Assembly-06 (~87k), Assembly-02 (~74k), Packaging-11 (~73k).
- **Lowest producers:** CNC machines (~38-41k), Molding-12 and Packaging-07.
- **Highest downtime:** Packaging-11 (~1.84k min), Assembly-10 (~1.78k), Assembly-06 (~1.72k), Molding-12 (~1.62k).


![Machine Performance](../images/machine%20overview.png)

### Quality & Downtime Analysis
- 18.57k defective of 629.93k inspected .
- Defects are spread evenly across products (Sensor Module highest at ~3.4k) and across defect types.
- **Downtime by reason (~min):** Preventive Maintenance 3.2k, Material Shortage 3.2k, Operator Delay 3.2k, Tool Change 2.95k, Mechanical Failure 2.9k, Electrical Fault 2.65k.
- About half of downtime comes from material shortage, operator delay and tool change (all controllable).


![Analysis](../images/quality.png)

---

## 5. Overall Findings

1. **Throughput is the main loss:** about 12% below ideal output.
2. **The gap is systemic:** near-identical performance across every plant, line and machine points to ideal-rate assumptions, changeovers or line balancing.
3. **Quality is healthy** and has no single problem product or defect type.
4. **Downtime is mostly avoidable:** process and supply causes outweigh equipment faults (~30%).
5. **Output is unstable day to day,** suggesting scheduling gaps or intermittent stoppages.
6. **Assembly-06 and Packaging-11** are both high-volume and high-downtime, so they carry the most impact.


---

## 6. Recommendations

1. Validate the ideal-rate benchmark and investigate speed losses and micro-stops.
2. Improve material availability to reduce shortage downtime.
3. Cut operator delay and tool-change time with standard work and quick changeovers.
4. Prioritise reliability work on Assembly-06, Assembly-10, Packaging-11 and Molding-12.
5. Investigate low CNC output (cycle time, scheduling, job mix).
6. Smooth daily production by studying the lowest-output days.
7. Target Sensor Module defects while monitoring dimensional and electrical causes.

---
