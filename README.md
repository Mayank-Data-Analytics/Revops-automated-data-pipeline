# RevOps Automated Data Architecture 🚀

## Executive Summary
This capstone project demonstrates an end-to-end, enterprise-grade data architecture. It is designed to automatically extract raw sales data, transform it using statistical engines, and deploy the cleaned data to a highly secure, interactive business intelligence dashboard for executive decision-making.

## Technical Stack
* **Data Engineering (ETL):** Python (Pandas, SQLAlchemy, Schedule)
* **Database Management:** SQL (Window Functions, Views, CTEs)
* **Prescriptive Analytics:** Python (Scipy for A/B Testing & P-Value calculations)
* **Business Intelligence (UI/UX):** Power BI (DAX, App-Navigation, Row-Level Security)

## Project Architecture Flow
1. **The Gold Layer:** Raw CSV data is ingested, cleaned, and modeled into a star schema using Python and SQL.
2. **Automated Scheduling:** Python's `schedule` library runs daily ETL pipelines to refresh the cloud-ready engine without manual intervention.
3. **Statistical Validation:** A/B testing scripts run alongside the pipeline to block the deployment of losing business features.
4. **Executive Dashboarding:** Clean data is visualized in a custom Power BI interface utilizing dynamic report tooltips and strict Row-Level Security (RLS) to ensure data governance.

---
*Built as the final capstone for a structured data architecture sprint.*
