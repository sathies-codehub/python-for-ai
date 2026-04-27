import os
import pandas as pd
import openpyxl
import json

current_path = os.getcwd()
print(current_path)

data_path = "data/sales.csv"

# Read CSV file
df = pd.read_csv(data_path)
print(df)


# Quick operation: calculate total for each row
df['Total'] = df['quantity'] * df['price']
print(df)


# Create output directory
os.makedirs("output", exist_ok=True)

# Save as different formats
# 1. JSON format (good for web APIs)
df.to_json("output/sales.json", orient='records', indent=2)

# 2. Excel format (good for sharing)
df.to_excel('output/sales.xlsx', index=False)

# 3. Updated CSV (with our new total column)
df.to_csv('output/sales_with_totals.csv', index=False)

print("\nFiles saved:")
print("- output/sales_data.json")
print("- output/sales_data.xlsx") 
print("- output/sales_with_totals.csv")


with open('data/sales_txt.txt') as f:
    text = f.read()
    print(text)


