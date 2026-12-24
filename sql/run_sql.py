import sqlite3

# Connect to database
connection = sqlite3.connect("sql/customer_churn.db")
cursor = connection.cursor()

# Read SQL queries
with open("sql/customer_analysis.sql", "r") as file:
    sql_script = file.read()

# Execute each query
queries = sql_script.split(";")

for i, query in enumerate(queries, 1):
    if query.strip():
        print(f"\n{'='*40}")
        print(f"QUERY {i}")
        print("="*40)

        cursor.execute(query)
        results = cursor.fetchall()

        for row in results:
            print(row)

connection.close()

print("\nSQL ANALYSIS COMPLETED SUCCESSFULLY!")