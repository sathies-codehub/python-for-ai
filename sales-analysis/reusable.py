from helper import calculate_total, format_currency
import pandas as pd

df = pd.read_csv('data/sales.csv')
print(df)

totals = []

for index, row in df.iterrows():
    total = calculate_total(row['quantity'], row['price'])
    totals.append(total)

df['total'] = totals

print(df)

for index, row in df.iterrows():
    formatted_total = format_currency(row['total'])
    print(f"formatter toal is {formatted_total}")



# Show grand total
grand_total = df['total'].sum()
formatted_grand_total = format_currency(grand_total)
print(f"\nGrand Total: {formatted_grand_total}")