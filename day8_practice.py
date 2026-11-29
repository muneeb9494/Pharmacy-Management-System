import functions

medicines = functions.Load_JSON(
    "Pharmacy-Management-System/data/medicines.json",
    {"Medicines": []}
)

purchases = functions.Load_JSON(
    "Pharmacy-Management-System/data/purchases.json",
    []
)

sales = functions.Load_JSON(
    "Pharmacy-Management-System/data/sales.json",
    []
)

print("Medicines:", medicines)
print("Purchases:", purchases)
print("Sales:", sales)