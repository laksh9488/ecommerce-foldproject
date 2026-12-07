import sqlite3
import pandas as pd

# 1. Clean aana CSV files-a read panrom
clean_orders = pd.read_csv("clean_ecommerce_data.csv")
rejected_orders = pd.read_csv("rejected_orders.csv")
city_sales = pd.read_csv("city_sales_report.csv")
customer_summary = pd.read_csv("customer_summary_report.csv")

# 2. 'ecommerce_dw.db' nu oru SQLite Database connect/create panrom
conn = sqlite3.connect("ecommerce_dw.db")
print("Database 'ecommerce_dw.db' connected!")

# 3. Pandas DataFrames-a SQL Tables-ah database kulla save panrom
clean_orders.to_sql("fact_orders", conn, if_exists="replace", index=False)
rejected_orders.to_sql("audit_rejected_orders", conn, if_exists="replace", index=False)
city_sales.to_sql("dim_city_sales", conn, if_exists="replace", index=False)
customer_summary.to_sql("dim_customer_summary", conn, if_exists="replace", index=False)

print("4 SQL Tables successfully database-kulla create & load aagiduchu!")

# 4. Database-la irundhu SQL Query run panni verify panrom
print("\n--- SQL Query Output: Chennai High-Value Delivered Orders ---")
query = """
SELECT 
    order_id,
    customer_name,
    product_name,
    quantity,
    total_amount
FROM fact_orders
WHERE city = 'Chennai' AND status = 'Delivered'
ORDER BY total_amount DESC;
"""

sql_result = pd.read_sql_query(query, conn)
print(sql_result)

# Database connection close panrom
conn.close()