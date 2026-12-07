
import pandas as pd
from pathlib import Path

# Find customers.csv in the same folder as this Python file
file_path = Path(__file__).parent / "customers.csv"

# Read CSV file
df = pd.read_csv(file_path)

# Display all customer data
print(df)

# Count total customers
print("Total Customers:", len(df))

# Display Chennai customers
print("\nChennai Customers:")
print(df[df["city"] == "Chennai"])
