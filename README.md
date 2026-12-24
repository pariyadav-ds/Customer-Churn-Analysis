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

```bash
pip install -r requirements.txt
```

**5. Run the dashboard**

```bash
streamlit run dashboard/app.py
```

## 💡 Conclusion

This project demonstrates the application of Python, SQL and data visualisation techniques to analyse customer churn and identify useful business insights.

It highlights how data-driven analysis can support better customer retention strategies and business decision-making.

---

**Author:** Pari Yadav  
**GitHub:** [pariyadav-ds](https://github.com/pariyadav-ds)
