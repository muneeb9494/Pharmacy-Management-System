
import functions
import json
from datetime import datetime

with open("Pharmacy-Management-System/data/sales.json", "r") as f:
    sales = json.load(f)

medicine = functions.search()

if medicine is None:
    print("Medicine not found")
else:
    print("Medicine found!")
    print("Medicine:", medicine["Name"])
    print("Available quantity:", medicine["Quantity"])
    print("Selling price:", medicine["S_price"])

    req_quantity = int(input("Enter quantity to sell: "))

    if req_quantity <= 0:
        print("Please enter a valid quantity")
    elif req_quantity <= medicine["Quantity"]:
        medicine["Quantity"] -= req_quantity
        sale_value = req_quantity * medicine["S_price"]
        sale_id = len(sales) + 1
        sale_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        sale_record = {
            "Sale_ID": sale_id,
            "Name": medicine["Name"],
            "Batch": medicine["Batch"],
            "S_price": medicine["S_price"],
            "Quantity": req_quantity,
            "Total": sale_value,
            "Date": sale_date
        }

        sales.append(sale_record)

        with open("Pharmacy-Management-System/data/medicines.json", "w") as f:
            json.dump(functions.medicines, f, indent=4)

        with open("Pharmacy-Management-System/data/sales.json", "w") as f:
            json.dump(sales, f, indent=4)

        print("\nSale successful!")
        print("Medicine:", medicine["Name"])
        print("Selling price per unit:", medicine["S_price"])
        print("Quantity sold:", req_quantity)
        print("Total sale amount:", sale_value)
        print("Remaining quantity:", medicine["Quantity"])
        print("Sale history saved successfully!")
        print("Sale ID:", sale_id)
    else:
        print("Not sufficient quantity")
