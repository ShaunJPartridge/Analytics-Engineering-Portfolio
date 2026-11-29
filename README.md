# Analytics Engineering Portfolio

Hi, I'm Shaun Partridge — an Analytics Engineer with a background spanning cloud data pipelines, BI/dashboarding, and SQL-based analysis, largely built around real freight/logistics operations problems. This repo collects my project work, from a production GCP ingestion pipeline down to foundational SQL/Python/R case studies.

**Core skills:** Python · SQL (SQL Server, BigQuery) · dbt · GCP (BigQuery, Pub/Sub, Cloud Functions, GCS) · Power BI · R · ETL/ELT pipeline design

---

## ☁️ Cloud Data Engineering

### [FMCSA Carrier Safety Vetting Platform](GCP/FMCSA-Carrier-Safety-Platform)
A production-style GCP pipeline that ingests FMCSA carrier safety data (census, crash, and inspection records) through Cloud Storage → Pub/Sub → Cloud Functions → BigQuery, with risk ratings surfaced in a live Power BI dashboard. Includes an architecture diagram, a documented rationale for using BigQuery load jobs over streaming inserts, and synthetic sample data for testing without live FMCSA credentials.

## 📊 Power BI

### [Using BI to Optimize Last-Mile Logistics](Power%20BI/Using%20BI%20to%20Optimize%20Last-Mile%20Logistics)
Analysis of 30,000+ delivery records to diagnose delivery-performance decline, covering customer behavior, delivery performance, product trends, and traffic impact.

### [Warehouse Performance Analysis (Part 2 — Visualization)](Power%20BI/Warehouse%20Performance%20Analysis)
Dashboard layer on top of the SQL analysis below — presents MAE, turnaround time, and order volume across warehouses to benchmark performance against one another.

### [AdventureWorks KPI Analysis](Power%20BI/AdventureWorks)
KPI tracking, regional performance comparison, and product-trend analysis for a simulated global manufacturing company, using Microsoft's AdventureWorks sample dataset.

## 🗄️ SQL

### [Warehouse Performance Analysis (Part 1 — Data Modeling)](SQL/Warehouse%20Performance%20Analysis)
SQL-driven evaluation of warehouse branch performance and customer behavior for a simulated supply-chain company, aimed at reducing cost and improving fulfillment efficiency. Paired with the Power BI dashboard above.

### [NFL Team Stat Trends, 2018–2022](SQL/NFL-2018-to-2022-team-trends)
BigQuery analysis of all 32 NFL teams' stats across five seasons to surface trends common to winning vs. losing records.

## 🐍 Python

### [Telecom Customer Churn Analysis](Python/Customer-Churn-Prediction-Project)
Analysis of a telecom company's customer churn problem to identify the drivers behind cancellations and reduce revenue loss.

### [Average Age of Death from COVID-19](Python/Avg-Covid-Death-Project)
A Python script that parses raw COVID-19 death-count data and computes the mean age and standard deviation of death, writing results to file.

## 📈 R

### [Bike-Share Case Study: Member vs. Casual Riders](R/Bike-sharing%20Company%20Case%20Study)
Capstone case study (Google Data Analytics Professional Certificate) analyzing ridership data to differentiate casual and member biking patterns and recommend a growth strategy.

---

*Each project folder has its own README with the full data analysis process — problem definition, data collection/cleaning, analysis, and findings.*
