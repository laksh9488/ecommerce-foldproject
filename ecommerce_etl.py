import logging
import pandas as pd

# 1. Logging Setup (Enna nadandhuchu nu 'pipeline.log' file-la record aagum)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler("pipeline.log"), logging.StreamHandler()]
)

try:
    logging.info("E-Commerce ETL Pipeline start aagiduchu...")

    # 2. Extract: Moonu CSV files-aiyum read panrom
    customers = pd.read_csv("customers.csv")
    products = pd.read_csv("products.csv")
    orders = pd.read_csv("orders.csv")
    logging.info(f"Total Raw Orders read: {len(orders)}")

    # 3. Validation & Separating Rejected Records (Thappana data-va pirikkurom)
    orders["rejection_reason"] = ""

    # Rule A: Missing customer_id or product_id
    missing_mask = orders["customer_id"].isna() | orders["product_id"].isna()
    orders.loc[missing_mask, "rejection_reason"] += "Missing Customer/Product ID; "

    # Rule B: Invalid Quantity (<= 0)
    bad_qty_mask = orders["quantity"] <= 0
    orders.loc[bad_qty_mask, "rejection_reason"] += "Invalid Quantity (<= 0); "

    # Rule C: Duplicate Order IDs
    dup_mask = orders.duplicated(subset=["order_id"], keep="first")
    orders.loc[dup_mask, "rejection_reason"] += "Duplicate Order ID; "

    # Rejected & Valid data-va thani thaniya pirikkurom
    rejected_orders = orders[orders["rejection_reason"] != ""].copy()
    valid_orders = orders[orders["rejection_reason"] == ""].drop(columns=["rejection_reason"]).copy()

    logging.info(f"Valid Orders: {len(valid_orders)} | Rejected Orders: {len(rejected_orders)}")

    # 4. Transform: Join Tables & Calculate Revenue
    merged_data = valid_orders.merge(customers, on="customer_id", how="left")
    merged_data = merged_data.merge(products, on="product_id", how="left")
    merged_data["total_amount"] = merged_data["quantity"] * merged_data["price"]

    # Delivered orders mattum vachi Business Reports edukkurom
    delivered = merged_data[merged_data["status"] == "Delivered"]

    # Report A: City-Wise Sales
    city_sales = delivered.groupby("city", as_index=False).agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_amount", "sum")
    )

    # Report B: Customer Purchase Summary (Top Customers)
    customer_summary = delivered.groupby(["customer_id", "customer_name", "city"], as_index=False).agg(
        orders_count=("order_id", "count"),
        total_spent=("total_amount", "sum")
    ).sort_values(by="total_spent", ascending=False)

    # Report C: Product Performance (Top Selling Products)
    product_summary = delivered.groupby(["product_id", "product_name", "category"], as_index=False).agg(
        units_sold=("quantity", "sum"),
        product_revenue=("total_amount", "sum")
    ).sort_values(by="product_revenue", ascending=False)

    # 5. Load: Ella outputs-aiyum CSV files-la save panrom
    merged_data.to_csv("clean_ecommerce_data.csv", index=False)
    rejected_orders.to_csv("rejected_orders.csv", index=False)
    city_sales.to_csv("city_sales_report.csv", index=False)
    customer_summary.to_csv("customer_summary_report.csv", index=False)
    product_summary.to_csv("product_performance_report.csv", index=False)

    logging.info("Ella clean files, rejected report, matrum business reports save aagiduchu!")

except Exception as e:
    logging.error(f"Pipeline-la error vandhirukku: {e}")