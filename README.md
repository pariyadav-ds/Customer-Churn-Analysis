# 📊 Customer Churn Analysis

### Telecom Customer Retention Analysis using Python, SQL & Streamlit

## 📌 Project Overview

Customer Churn Analysis is a data analytics project that explores customer behaviour and identifies patterns associated with customer churn in the telecommunications industry.

The project analyses customer data to understand why customers leave a service and provides insights that can help businesses improve customer retention.

## 🎯 Objectives

- Analyse customer churn patterns.
- Identify the percentage of customers who discontinue services.
- Compare customer tenure between churned and retained customers.
- Analyse monthly charges and their relationship with churn.
- Explore churn across different contract types.
- Present insights through an interactive dashboard.

## 🛠️ Tools & Technologies

- Python
- Pandas
- NumPy
## Project Overview
This project analyses customer churn in a telecommunications company to identify customer retention patterns and understand factors influencing customer loss.

## Tools & Technologies
- Python
- Pandas
- Matplotlib
- Seaborn
- SQL
- Streamlit
- Plotly

## 📂 Project Structure

```text
Customer_Churn_Analysis/
│
├── dashboard/
│   ├── app.py
│   └── visualisation_images/
│
├── data/
│   └── Telco-Customer-Churn.csv
│
├── notebooks/
│   ├── 01_data_analysis.py
│   ├── 02_visualizations.py
│   ├── BUSINESS_INSIGHTS.md
│   └── README.md
│
├── sql/
│   ├── customer_analysis.sql
│   ├── setup_database.py
│   └── run_sql.py
│
├── main.py
├── requirements.txt
└── README.md
```

## 📈 Key Findings

- Total customers analysed: 7,032
- Customers who churned: 1,869
- Overall churn rate: approximately 26.54%.
- Average monthly charges for churned customers: 74.44.
- Average monthly charges for retained customers: 61.27.

The analysis also explores differences in customer tenure and churn across contract categories.

## 📊 Dashboard Features

- Customer churn distribution.
- Churn by contract type.
- Monthly charges distribution.
- Customer tenure versus churn.
- Interactive contract-type filtering.

## 📊 Project Visualizations

### Customer Churn Distribution
![Churn Distribution](dashboard/churn_distribution.png)

### Churn by Contract
![Churn by Contract](dashboard/churn_by_contract.png)

### Monthly Charges
![Monthly Charges](dashboard/monthly_charges.png)

### Tenure vs Churn
![Tenure vs Churn](dashboard/tenure_vs_churn.png)
  

## 🚀 How to Run the Project

**1. Clone the repository**

```bash
git clone https://github.com/pariyadav-ds/Customer-Churn-Analysis.git
```

**2. Open the project folder**

```bash
cd Customer-Churn-Analysis
```

**3. Create and activate a virtual environment**

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

**4. Install dependencies**

## Project Workflow
1. Data cleaning and preprocessing
2. Exploratory Data Analysis (EDA)
3. Customer churn analysis
4. SQL-based data querying
5. Data visualization
6. Interactive dashboard development

## Key Business Insights
- Approximately 26.54% of customers have churned.
- Customers who churn have higher average monthly charges.
- Customer tenure is analysed to understand retention patterns.

## Project Structure
- `data/` – Dataset
- `notebooks/` – Python analysis and business insights
- `sql/` – SQL queries
- `dashboard/` – Streamlit dashboard and visualizations
- `main.py` – Main project file

## How to Run

Install dependencies:
>>>>>>> 957ac9d (Add project README)

```bash
pip install -r requirements.txt
```

**5. Run the dashboard**
Run the dashboard:
>>>>>>> 957ac9d (Add project README)

```bash
streamlit run dashboard/app.py
```

## 💡 Conclusion

This project demonstrates the application of Python, SQL and data visualisation techniques to analyse customer churn and identify useful business insights.

It highlights how data-driven analysis can support better customer retention strategies and business decision-making.

---

**Author:** Pari Yadav  
**GitHub:** [pariyadav-ds](https://github.com/pariyadav-ds)
=======
## Conclusion
This project demonstrates how Python, SQL and data visualization can be used to analyse customer behaviour and support data-driven business decisions.
>>>>>>> 957ac9d (Add project README)
