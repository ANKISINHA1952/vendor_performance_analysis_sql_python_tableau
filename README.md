# Vendor-Performance-Analysis/

## 📊 Vendor Performance Analysis – Retail Inventory & Sales

Analyzing vendor efficiency, profitability, and inventory performance to support strategic purchasing and inventory decisions using **Python, SQL concepts, and Tableau dashboards**.

---

## 📑 Table of Contents
- Overview
- Business Problem
- Dataset
- Tools & Technologies
- Project Structure
- Data Cleaning & Preparation
- Exploratory Data Analysis (EDA)
- Research Questions & Key Findings
- Key Metrics & Calculations
- Dashboard
- How to Run This Project
- Final Recommendations
- Author & Contact

---

## 🔍 Overview
This project evaluates **vendor performance** in a retail inventory environment by analyzing sales, purchases, profit margins, stock turnover, and unsold capital.  
The outcome is an **interactive Tableau dashboard** supported by Python-based analysis.

---

## 🧠 Business Problem
Retail businesses work with multiple vendors and brands. Without structured analysis, it becomes difficult to:
- Identify top and low performing vendors
- Track profitability and inventory efficiency
- Reduce unsold inventory and blocked capital

**Objective:** Build a data-driven vendor performance monitoring system.

---

## 📂 Dataset
Vendor-level aggregated retail data.

**Key columns:**
- Vendor Name  
- Brand  
- Actual Price  
- Purchase Price  
- Total Purchase Quantity  
- Profit Margin  
- Sales to Purchase Ratio  
- Stock Turnover  

---

## 🛠 Tools & Technologies
- Python (Pandas, NumPy)
- Matplotlib, Seaborn
- Tableau Public
- Git & GitHub

---

## 🗂 Project Structure
```
Vendor-Performance-Analysis/
│
├── data/
│   └── vendor_sales_summary.csv
├── notebooks/
│   ├── exploratory_data_analysis.ipynb
│   └── vendor_performance_analysis.ipynb
├── dashboard/
│   └── tableau_dashboard_screenshots/
└── README.md
```

---

## 🧹 Data Cleaning & Preparation
- Removed invalid and zero-sales records
- Converted data types
- Handled price and freight outliers
- Created vendor-level metrics

---

## 📊 Exploratory Data Analysis (EDA)
- Identified high freight and price outliers
- Found strong correlation between purchase and sales price
- Observed negative relation between profit margin and sales price

---

## 🔎 Research Questions & Key Findings
- 198 brands identified with low sales but high margins
- Top 10 vendors contribute ~65.7% of purchases
- Bulk purchasing gives ~72% cost savings
- ₹2.71M unsold inventory detected

---

## 🧮 Key Metrics & Calculations
- **Total Sales** = Actual Price × Quantity  
- **Total Purchase** = Purchase Price × Quantity  
- **Gross Profit** = Sales − Purchase  
- **Profit Margin** = Gross Profit / Sales  
- **Unsold Capital** = Purchase − Sales (when ratio < 1)

---

## 📈 Dashboard
Interactive Tableau dashboard with:
- KPI cards
- Donut, bar, and scatter charts
- Vendor & brand performance analysis

*(Add Tableau screenshots here)*

---

## ▶️ How to Run This Project
```bash
git clone https://github.com/ANKISINHA1952/vendor-performance-analysis.git
```

Open notebooks and view Tableau dashboard.

---

## 🚀 Final Recommendations
- Diversify vendor base
- Optimize bulk purchasing
- Clear unsold inventory strategically
- Improve focus on underperforming vendors

---

## 👤 Author & Contact
**Ankit Sinha**  
Data Scientist  

📧 Email: ankitsinha1952@gmail.com  
🔗 LinkedIn: https://www.linkedin.com/in/ankit-data-scientist/  
💻 GitHub: https://github.com/ANKISINHA1952  

⭐ If you find this project useful, consider starring the repository!
