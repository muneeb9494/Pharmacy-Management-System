# AI Assistance: ChatGPT (OpenAI) was used for programming guidance, code suggestions, debugging, and understanding Python concepts during development.
import functions
import json
from datetime import datetime


def Purchase_Medicine():

    with open("Pharmacy-Management-System/data/purchases.json", "r") as f:
        purchases = json.load(f)

    Name = input("Enter medicine name: ").strip()
    Batch = input("Enter medicine batch: ").strip()

    medicine = None

    for med in functions.medicines["Medicines"]:
        if med["Batch"].lower() == Batch.lower():
            medicine = med
            break

    P_Price = functions.Get_Float("Enter purchase price: ")
    Quantity = functions.Get_Integer("Enter purchased quantity: ")

    if P_Price <= 0 or Quantity <= 0:
        print("Please enter valid purchase price and quantity")
        return

    Total = P_Price * Quantity

    if medicine is not None:
        medicine["Quantity"] += Quantity
        medicine["P_Price"] = P_Price
        print("Existing medicine stock updated!")

    else:
        S_Price = functions.Get_Float("Enter selling price: ")

        if S_Price <= 0:
            print("Please enter a valid selling price")
            return

        new_medicine = {
            "Name": Name,
            "P_Price": P_Price,
            "S_price": S_Price,
            "Batch": Batch,
            "Quantity": Quantity
        }

        functions.medicines["Medicines"].append(new_medicine)
        print("New medicine added successfully!")

    Purchase_ID = len(purchases) + 1
    Date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    purchase_record = {
        "Purchase_ID": Purchase_ID,
        "Name": Name,
        "Batch": Batch,
        "P_Price": P_Price,
        "Quantity": Quantity,
        "Total": Total,
        "Date": Date
    }

    purchases.append(purchase_record)

    with open("Pharmacy-Management-System/data/medicines.json", "w") as f:
        json.dump(functions.medicines, f, indent=4)

    with open("Pharmacy-Management-System/data/purchases.json", "w") as f:
        json.dump(purchases, f, indent=4)

    print("\nPurchase completed successfully!")
    print("Medicine:", Name)
    print("Batch:", Batch)
    print("Purchase quantity:", Quantity)
    print("Purchase price:", P_Price)
    print("Total purchase amount:", Total)
    print("Purchase ID:", Purchase_ID)
    print("Purchase date:", Date)


def Sell_Medicine():

    with open("Pharmacy-Management-System/data/sales.json", "r") as f:
        sales = json.load(f)

    medicine = functions.search()

    if medicine is None:
        print("Medicine not found")
        return

    print("Medicine found!")
    print("Medicine:", medicine["Name"])
    print("Available quantity:", medicine["Quantity"])
    print("Selling price:", medicine["S_price"])

    req_quantity = functions.Get_Integer("Enter quantity to sell: ")
    if req_quantity <= 0:
        print("Please enter a valid quantity")
        return

    if req_quantity > medicine["Quantity"]:
        print("Not sufficient quantity")
        return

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
    print("Quantity sold:", req_quantity)
    print("Selling price per unit:", medicine["S_price"])
    print("Total sale amount:", sale_value)
    print("Remaining stock:", medicine["Quantity"])
    print("Sale ID:", sale_id)
    print("Sale date:", sale_date)

def Display_Medicines():

    medicines = functions.medicines["Medicines"]

    if len(medicines) == 0:
        print("No medicines available")
        return

    print("\n========== MEDICINE INVENTORY ==========")

    for i, medicine in enumerate(medicines, start=1):
        print(f"\nMedicine {i}")
        print("Name:", medicine["Name"])
        print("Batch:", medicine["Batch"])
        print("Purchase Price:", medicine["P_Price"])
        print("Selling Price:", medicine["S_price"])
        print("Available Quantity:", medicine["Quantity"])

    print("\n========================================")


def Purchase_Report():

    with open("Pharmacy-Management-System/data/purchases.json", "r") as f:
        purchases = json.load(f)

    if len(purchases) == 0:
        print("No purchase records available")
        return

    total_purchase = 0

    print("\n========== PURCHASE REPORT ==========")

    for purchase in purchases:
        print("\nPurchase ID:", purchase["Purchase_ID"])
        print("Medicine:", purchase["Name"])
        print("Batch:", purchase["Batch"])
        print("Quantity:", purchase["Quantity"])
        print("Purchase Price:", purchase["P_Price"])
        print("Total:", purchase["Total"])
        print("Date:", purchase["Date"])

        total_purchase += purchase["Total"]

    print("\nTotal Purchase Amount:", total_purchase)
    print("=====================================")

def Sales_Report():

    with open("Pharmacy-Management-System/data/sales.json", "r") as f:
        sales = json.load(f)

    if len(sales) == 0:
        print("No sales records available")
        return

    total_sales = 0

    print("\n========== SALES REPORT ==========")

    for sale in sales:
        print("\nSale ID:", sale["Sale_ID"])
        print("Medicine:", sale["Name"])
        print("Batch:", sale["Batch"])
        print("Quantity Sold:", sale["Quantity"])
        print("Selling Price:", sale["S_price"])
        print("Total:", sale["Total"])
        print("Date:", sale["Date"])

        total_sales += sale["Total"]

    print("\nTotal Sales Amount:", total_sales)
    print("=================================")


def Main_Menu():

    while True:

        print("\n========== PHARMACY MANAGEMENT SYSTEM ==========")
        print("1. Purchase Medicine")
        print("2. Sell Medicine")
        print("3. Display All Medicines")
        print("4. Purchase Report")
        print("5. Sales Report")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            Purchase_Medicine()

        elif choice == "2":
            Sell_Medicine()

        elif choice == "3":
            Display_Medicines()

        elif choice == "4":
            Purchase_Report()

        elif choice == "5":
            Sales_Report()

        elif choice == "6":
            print("Thank you for using Pharmacy Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


Main_Menu()