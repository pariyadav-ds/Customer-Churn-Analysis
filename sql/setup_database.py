import pandas as pd
import sqlite3

# Load the dataset
df = pd.read_csv("data/Telco-Customer-Churn.csv")

# Clean TotalCharges
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# Create SQLite database
connection = sqlite3.connect("sql/customer_churn.db")

# Import dataset as SQL table
df.to_sql("customers", connection, if_exists="replace", index=False)

print("Database created successfully!")
print("Total records:", len(df))

print(df.columns.tolist())
print(df.head(2))
connection.close()