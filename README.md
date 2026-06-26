# 🛒 Superstore Sales Data Analysis

> **End-to-end EDA, Statistical Analysis & Business Insights using Python**

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.0-green?logo=pandas)
![Seaborn](https://img.shields.io/badge/Seaborn-0.12-orange)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7-red)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## 📋 Project Overview

This project analyzes **10,000+ US Superstore sales transactions (2021–2024)** to uncover revenue trends, profitability drivers, regional performance gaps, and customer segmentation insights.

The goal: translate raw transactional data into **3 actionable business recommendations** using Python-based EDA and statistical analysis.

---

## 📊 KPI Summary

| Metric | Value |
|--------|-------|
| Total Revenue | $32.8 Million |
| Total Profit | $2.6 Million |
| Avg Profit Margin | 7.9% |
| Total Orders | 10,000 |
| Date Range | Jan 2021 – Dec 2024 |

---

## 📁 Project Structure

```
superstore-sales-analysis/
│
├── data/
│   ├── superstore_sales.csv       # Main dataset (10,000 rows)
│   └── insights_report.txt        # Auto-generated insights summary
│
├── images/
│   ├── 01_kpi_dashboard.png
│   ├── 02_monthly_revenue_trend.png
│   ├── 03_sales_profit_by_category.png
│   ├── 04_top10_subcategories.png
│   ├── 05_regional_heatmap.png
│   ├── 06_discount_vs_margin.png
│   ├── 07_segment_revenue_share.png
│   └── 08_yoy_growth.png
│
├── scripts/
│   ├── generate_data.py           # Dataset generation script
│   └── analysis.py                # Full analysis + chart generation
│
├── Superstore_Sales_Analysis.ipynb  # Main Jupyter notebook
└── README.md
```

---

## 📈 Analysis Performed

### 1. Exploratory Data Analysis (EDA)
- Shape, data types, missing values check
- Statistical summary (mean, std, min/max, quartiles) across all numeric columns
- Feature engineering: Profit Margin, Ship Days, Year, Month

### 2. Revenue Trend Analysis
- Monthly revenue trend plotted across all 4 years (2021–2024)
- Seasonal patterns and peak months identified

### 3. Category & Sub-Category Analysis
- Sales vs Profit compared across Technology, Furniture, Office Supplies
- Top 10 revenue-generating sub-categories ranked

### 4. Regional Heatmap
- Revenue broken down by Region × Category using pivot table
- West vs South performance gap quantified

### 5. Statistical Correlation Analysis
- Pearson correlation coefficient: Discount vs Profit Margin
- Scatter plot with trend line across 1,500 sampled transactions
- Category-wise breakdown of discount impact

### 6. Customer Segmentation
- Revenue share: Consumer vs Corporate vs Home Office
- YoY growth rate calculated and visualized

---

## 🖼️ Sample Visualizations

### KPI Dashboard
![KPI Dashboard](images/01_kpi_dashboard.png)

### Monthly Revenue Trend
![Monthly Trend](images/02_monthly_revenue_trend.png)

### Discount vs Profit Margin
![Discount Scatter](images/06_discount_vs_margin.png)

### Regional Heatmap
![Heatmap](images/05_regional_heatmap.png)

---

## 💡 Key Business Insights

### 1. High Discounts Kill Profitability
Discounts above **30% consistently push Furniture orders into negative profit margins**.
→ **Recommendation:** Cap Furniture discounts at 20% to recover estimated margin loss.

### 2. Technology is the Highest-Margin Category
Technology delivers **9.1% average profit margin** — the best of all categories — but has fewer order volumes compared to Office Supplies.
→ **Recommendation:** Run targeted Technology promotions to grow order volume without sacrificing margin.

### 3. West Region Outperforms South by ~25%
The West region leads all geographies in revenue generation. South region shows the same product mix potential but underperforms.
→ **Recommendation:** Replicate West region's sales strategies (product mix + segment focus) in the South to close the 25% revenue gap.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10 | Core language |
| Pandas | Data loading, cleaning, EDA |
| NumPy | Statistical computations |
| Matplotlib | Custom charts and visualizations |
| Seaborn | Heatmaps and correlation plots |
| Jupyter Notebook | Interactive analysis environment |

---

## ▶️ How to Run

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/superstore-sales-analysis.git
cd superstore-sales-analysis

# 2. Install dependencies
pip install pandas numpy matplotlib seaborn jupyter

# 3. Generate dataset (if needed)
python scripts/generate_data.py

# 4. Run full analysis + charts
python scripts/analysis.py

# 5. Or open the Jupyter Notebook
jupyter notebook Superstore_Sales_Analysis.ipynb
```

---

## 👤 Author

**Tapas Singh**  
B.Tech Information Technology | MIET, Meerut (2023–2027)  
📧 singhtapas2003@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/tapas-singh-60ab32290)

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).
