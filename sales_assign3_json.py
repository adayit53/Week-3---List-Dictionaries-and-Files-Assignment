# Create sales data list
sales_data = []
# Imports
import csv
import json
# Open file & Data Processing
with open("SalesJan2009.csv", "r", encoding="utf-8-sig") as file:
    csv_reader = csv.reader(file)

    for row in csv_reader:
        if not row:
            continue   #
        sales = {
            "Transaction_date" : row[0].strip().replace('"', ""),
            "Product" : row[1].strip().replace('"', ""),
            "Price": row[2].strip().replace('"', ""),
            "Payment_Type": row[3].strip().replace('"', ""),
            "Name": row[4].strip().replace('"', ""),
            "City": row[5].strip().replace('"', ""),
            "State": row[6].strip().replace('"', ""),
            "Country": row[7].strip().replace('"', "")
        }
# Dictionary sales_data list
        sales_data.append(sales)
# JSON File sales_data
with open("transaction_data.json", "w", encoding="utf-8") as json_file:
    json.dump(sales_data, json_file, indent=4)

print("CSV data has been converted to JSON and saved as transaction_data.json")

