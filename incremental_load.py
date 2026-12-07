import sqlite3
import pandas as pd

# 1. Database connect panrom
conn = sqlite3.connect("ecommerce_dw.db")

# 2. Pudhusa vandhirukka clean data-va read panrom
new_clean_data = pd.read_csv("clean_ecommerce_data.csv")

# 3. Database-la erkanave irukkara order_ids enna nu check panrom
existing_ids = pd.read_sql_query("SELECT order_id FROM fact_orders", conn)["order_id"].tolist()
print(f"Database-la erkanave irukkara orders count: {len(existing_ids)}")

# 4. Pudhu orders-a mattum filter panrom (Already DB-la illadhavai)
truly_new_orders = new_clean_data[~new_clean_data["order_id"].isin(existing_ids)]

if len(truly_new_orders) > 0:
    # Pudhu orders-a mattum table-la append panrom
    truly_new_orders.to_sql("fact_orders", conn, if_exists="append", index=False)
    print(f"Success! {len(truly_new_orders)} pudhu orders database-la add aagiduchu.")
else:
    print("Pudhu orders edhuvum illa. Duplicate load thavirkkappattadhu!")

# 5. Total records check panrom
total_count = pd.read_sql_query("SELECT COUNT(*) as total FROM fact_orders", conn)["total"][0]
print(f"Ippo Database 'fact_orders' table-la irukkara motha records: {total_count}")

conn.close()