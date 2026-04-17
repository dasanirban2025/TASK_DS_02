# Customer Churn Analysis Dashboard

## 📌 Project Overview
This project analyzes customer churn using **Python** for data cleaning & metrics calculation and **Power BI** for interactive dashboard visualization.  
The goal is to identify churn drivers, retention trends, and provide actionable business recommendations.

---

## 📂 Dataset
- **Raw dataset:** `Task02.csv`  
- **Cleaned dataset:** `Task02_cleaned.csv` (processed using Python)  

Cleaning steps included:
- Handling missing values  
- Converting data types  
- Removing duplicates  
- Feature engineering (`Revenue = tenure * MonthlyCharges`)  

---

## 🛠 Workflow
1. **Data Cleaning (Python)**  
   - Script: `clean_Task02.py`  
   - Tasks: missing values, type conversion, duplicates removal, feature engineering  

2. **Metrics Calculation (Python)**  
   - Script: `metrics_Task02.py`  
   - Metrics:  
     - Churn Rate  
     - Retention Rate  
     - Average Lifetime (months)  
     - Average Revenue per Customer  

3. **Dashboard (Power BI)**  
   - File: `Task02.pbix`  
   - **Download link:** [OneDrive Download](https://1drv.ms/u/c/c8311369dd3aed7f/IQCCQQGr-lOVTIcmsRD1AwfTASe8QN3eElR-RttDK-gm50I?e=aTCMcO)  
   - **Live link (browser view):** [Open Dashboard in Browser](https://app.powerbi.com/links/AqknS-PkTx?ctid=d2278c0b-4604-4170-abba-580972116dc2&pbi_source=linkShare)  

---

## 📊 Dashboard Highlights
### Dashboard Overview
![Dashboard Overview](dashboard_overview.png)

- **KPI Cards:** Churn %, Retention %, Avg Lifetime, Avg Revenue  
- **Bar Charts:** Churn by Contract, Churn by Payment Method  
- **Line Chart:** Retention trend by tenure  
- **Matrix/Heatmap:** Cohort retention analysis  

---

## 🔍 Insights
- **Churn Rate:** ~26.5% customers churn kar rahe hain  
- **Retention Rate:** ~73.5% customers retained hain  
- **Contract Type:**  
  - Month‑to‑Month contracts → highest churn  
  - Two‑Year contracts → strongest retention  
- **Payment Method:**  
  - Electronic check → highest churn  
  - Bank transfer/credit card → better retention  
- **Customer Lifetime:** Average tenure ~32 months  
- **Revenue Contribution:** Retained customers contribute significantly higher revenue  

---

## 💡 Recommendations
- **Contract Strategy:**  
  - Promote long‑term contracts (1‑year, 2‑year) with discounts & loyalty rewards  
  - Targeted retention campaigns for Month‑to‑Month customers  

- **Payment Method Strategy:**  
  - Encourage safer payment options (credit card, auto‑debit) for electronic check users  
  - Simplify payment experience to reduce churn  

- **Customer Onboarding & Support:**  
  - Strengthen onboarding & support in first 12 months  
  - Use personalized offers & proactive customer service  

- **Revenue Growth:**  
  - Loyalty programs for high‑value customers  
  - Cross‑sell/upsell services (Internet, TV, streaming) to increase average revenue  

---

## 🚀 Deliverables
- `clean_Task02.py` → Python cleaning script  
- `metrics_Task02.py` → Python metrics script  
- `Task02_cleaned.csv` → Cleaned dataset  
- `Task02.pbix` → Power BI dashboard  
- `dashboard_overview.png` → Dashboard screenshot  
- `README.md` → Documentation  

---

## ✅ Final Outcome
This end‑to‑end churn analysis project demonstrates **data cleaning, metrics calculation, and interactive dashboard building**.  
It provides clear insights into churn drivers and actionable recommendations for improving customer retention and revenue growth.
