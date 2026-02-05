# CloudKitchens Operational Optimization: Handover Bottleneck Analysis

## 1. Executive Summary
This project addresses a critical logistical challenge within a "Dark Kitchen" network operating 22 brands across 4 strategic locations. The primary objective was to identify and resolve a major bottleneck in the **Handover** process (delivery to the courier) that was compromising product quality and customer satisfaction. By building an end-to-end data pipeline, I identified a specific operational failure at the **Calle 80** location and proposed a data-driven intervention.

---

## 2. Business Case & Problem Statement
Despite having standardized and efficient production processes, the network faced significant delivery delays.
* **The Pain Point:** Extreme variations in courier wait times were leading to food temperature degradation and increased penalty risks from delivery platforms.
* **Strategic Objective:** Transition from manual oversight to an automated, data-driven audit system to pinpoint the exact moment and location of operational collapse.
* **Industrial Engineering Focus:** Ensuring that the output flow (logistics) is as efficient as the production line itself.

---

## 3. Technical Architecture (The Pipeline)
To ensure data integrity and scalability, the project was built using a professional engineering stack:

| Phase | Technology | Description |
| :--- | :--- | :--- |
| **Data Generation** | **Python** | Developed a simulator for 40,000 orders using Normal Distributions to reflect real-world manufacturing variability. |
| **ETL & Cleaning** | **Python** | Performed deep cleaning to ensure 100% data accuracy by removing logical inconsistencies. |
| **Infrastructure** | **PostgreSQL** | Migrated processed data into a structured relational database to enable high-performance complex queries and time-slot analysis. |
| **Business Intelligence** | **Power BI** | Designed a premium interactive dashboard focused on UI/UX to highlight anomalies for C-level decision-making. |

---

## 4. Key Findings & Results
The analysis revealed a "Logistical Decoupling" at the **Calle 80** branch:
* **Standardized Kitchens:** All locations maintained a consistent **18.04-minute average prep time**, proving that production is not the bottleneck.
* **The Smoking Gun:** Courier wait times at Calle 80 spiked to **28.42 minutes**, which is 180% higher than the network average.
* **Peak Failure:** The bottleneck peaks significantly at **9:00 AM**, indicating a collapse in dispatch management during the morning shift.

---

## 5. Conclusions & Recommendations
* **Conclusion:** The inefficiency is purely logistical (Handover), not a production capacity problem.
* **Strategic Recommendations:**
    1. **Physical Redesign:** Implement a "Grab & Go" zone at the Calle 80 location to streamline high-volume brand dispatch.
    2. **Algorithm Optimization:** Sync the courier notification trigger to the 90% completion mark of the kitchen process to minimize idle time on the counter.
    3. **Shift Reinforcement:** Temporarily reallocate dispatch personnel specifically for the 8:30 AM – 10:30 AM window.

---
**Developed by:** [Mateo Alba Botero](https://www.linkedin.com/in/mateoalbabotero/)
*Industrial Engineer | Business, Data & Processes Analyst*

---

## ⚠️ Disclaimer
**This project is for educational and portfolio purposes only.** All data analyzed in this repository is **fictional** and was synthetically generated using Python to simulate a real-world business scenario. This project does not contain real data from CloudKitchens, nor was it commissioned, endorsed, or authorized by the company. The use of the "CloudKitchens" name is strictly for contextual framing of the industrial engineering problem solved herein.