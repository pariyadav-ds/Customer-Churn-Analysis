#CUSTOMER CHURN AND RETENTION ANALYSIS

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Load dataset
df=pd.read_csv("data/Telco-Customer-Churn.csv")

#Display first five rows
print("FIRST FIVE ROWS")
print(df.head())

#Dataset information
print("\nDATASET INFORMATION")
df.info()

#Dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

#Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

#Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

#Churn distribution
print("\nCUSTOMER CHURN DISTRIBUTION")
print(df['Churn'].value_counts())

#Churn percentage
print("\nCHURN PERCENTAGE")
print(df["Churn"].value_counts(normalize=True)*100)
# FINAL BUSINESS INSIGHTS

print("\n========== BUSINESS INSIGHTS ==========")

# 1. Contract-wise churn percentage
print("\n1. CONTRACT-WISE CHURN")
print(
    pd.crosstab(
        df["Contract"],
        df["Churn"],
        normalize="index"
    ) * 100
)

# 2. Payment method-wise churn
print("\n2. PAYMENT METHOD-WISE CHURN")
print(
    pd.crosstab(
        df["PaymentMethod"],
        df["Churn"],
        normalize="index"
    ) * 100
)

# 3. Internet service-wise churn
print("\n3. INTERNET SERVICE-WISE CHURN")
print(
    pd.crosstab(
        df["InternetService"],
        df["Churn"],
        normalize="index"
    ) * 100
)

# 4. Average tenure
print("\n4. AVERAGE TENURE")
print(df.groupby("Churn")["tenure"].mean())

# 5. Average monthly charges
print("\n5. AVERAGE MONTHLY CHARGES")
print(df.groupby("Churn")["MonthlyCharges"].mean())

print("\n========== ANALYSIS FINISHED ==========")