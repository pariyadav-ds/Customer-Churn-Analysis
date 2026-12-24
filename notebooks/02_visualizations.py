import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("data/Telco-Customer-Churn.csv")

# Create output folder
os.makedirs("dashboard", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Customer Churn Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Distribution")
plt.xlabel("Customer Churn")
plt.ylabel("Number of Customers")
plt.savefig("dashboard/churn_distribution.png", dpi=300)
plt.show()

# 2. Churn by Contract Type
plt.figure(figsize=(9, 5))
sns.countplot(data=df, x="Contract", hue="Churn")
plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")
plt.xticks(rotation=15)
plt.savefig("dashboard/churn_by_contract.png", dpi=300)
plt.show()

# 3. Monthly Charges vs Churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="MonthlyCharges")
plt.title("Monthly Charges vs Customer Churn")
plt.xlabel("Customer Churn")
plt.ylabel("Monthly Charges")
plt.savefig("dashboard/monthly_charges.png", dpi=300)
plt.show()

# 4. Tenure vs Churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="tenure")
plt.title("Customer Tenure vs Churn")
plt.xlabel("Customer Churn")
plt.ylabel("Tenure (Months)")
plt.savefig("dashboard/tenure_vs_churn.png", dpi=300)
plt.show()

print("All 4 visualizations created successfully!")