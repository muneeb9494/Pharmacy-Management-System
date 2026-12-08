# AI Assistance: ChatGPT (OpenAI) was used for programming guidance, code suggestions, debugging, and understanding Python concepts during development.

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