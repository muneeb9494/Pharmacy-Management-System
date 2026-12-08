# AI Assistance: ChatGPT (OpenAI) was used for programming guidance, code suggestions, debugging, and understanding Python concepts during development.
import tkinter as tk
import json
from tkinter import ttk, messagebox
from datetime import datetime

root = tk.Tk()

root.title("Pharmacy Management System")
root.geometry("800x500")
root.configure(bg="#005500")

heading = tk.Label(
    root,
    text="Pharmacy Management System",
    font=("Arial", 22, "bold"),
    bg="#005500",
    fg="white"
)

heading.pack(pady=30)

dashboard = tk.Frame(root, bg="#005500")
dashboard.pack(pady=30)

inventory_btn = tk.Button(
    dashboard,
    text="Medicine Inventory",
    font=("Arial", 14),
    width=25,
    height=2,
    fg="#005500"
)
inventory_btn.pack(pady=10)

purchase_btn = tk.Button(
    dashboard,
    text="Purchase Medicine",
    font=("Arial", 14),
    width=25,
    height=2,
    fg="#005500"
)
purchase_btn.pack(pady=10)

sales_btn = tk.Button(
    dashboard,
    text="Sell Medicine",
    font=("Arial", 14),
    width=25,
    height=2,
    fg="#005500"
)
sales_btn.pack(pady=10)

reports_btn = tk.Button(
    dashboard,
    text="Reports",
    font=("Arial", 14),
    width=25,
    height=2,
    fg="#005500"
)
reports_btn.pack(pady=10)
exit_btn = tk.Button(
    dashboard,
    text="Exit",
    font=("Arial", 14),
    width=25,
    height=2,
    fg="white",
    bg="#990000",
    command=root.destroy
)
exit_btn.pack(pady=10)


def Display_Inventory():
    dashboard.pack_forget()
    heading.pack_forget()

    inventory_frame = tk.Frame(root, bg="white")
    inventory_frame.pack(fill="both", expand=True)

    inventory_heading = tk.Label(
        inventory_frame,
        text="Medicine Inventory",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#005500"
    )

    inventory_heading.pack(pady=20)

    columns = ("Name", "Batch", "P_Price", "S_price", "Quantity")

    tree = ttk.Treeview(
        inventory_frame,
        columns=columns,
        show="headings"
    )

    tree.heading("Name", text="Medicine Name")
    tree.heading("Batch", text="Batch")
    tree.heading("P_Price", text="Purchase Price")
    tree.heading("S_price", text="Selling Price")
    tree.heading("Quantity", text="Quantity")

    for column in columns:
        tree.column(column, width=140, anchor="center")

    tree.pack(fill="both", expand=True, padx=20, pady=20)

    try:
        with open("../data/medicines.json", "r") as f:
            medicines = json.load(f)

        for medicine in medicines["Medicines"]:
            tree.insert(
                "",
                "end",
                values=(
                    medicine["Name"],
                    medicine["Batch"],
                    medicine["P_Price"],
                    medicine["S_price"],
                    medicine["Quantity"]
                )
            )

    except FileNotFoundError:
        messagebox.showerror("Error", "Medicines JSON file not found.")

    except (json.JSONDecodeError, KeyError):
        messagebox.showerror("Error", "Medicines JSON file has invalid data.")

    def Back_To_Dashboard():
        inventory_frame.destroy()
        heading.pack(pady=30)
        dashboard.pack(pady=30)

    back_btn = tk.Button(
        inventory_frame,
        text="Back to Dashboard",
        font=("Arial", 12),
        command=Back_To_Dashboard
    )

    back_btn.pack(pady=10)


def Purchase_Medicine():
    dashboard.pack_forget()
    heading.pack_forget()

    purchase_frame = tk.Frame(root, bg="white")
    purchase_frame.pack(fill="both", expand=True)

    purchase_heading = tk.Label(
        purchase_frame,
        text="Purchase Medicine",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#005500"
    )
    purchase_heading.pack(pady=20)

    form = tk.Frame(purchase_frame, bg="white")
    form.pack(pady=10)

    name_label = tk.Label(form, text="Medicine Name", font=("Arial", 12), bg="white")
    name_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

    name_entry = tk.Entry(form, font=("Arial", 12), width=30)
    name_entry.grid(row=0, column=1, padx=10, pady=10)

    batch_label = tk.Label(form, text="Batch Number", font=("Arial", 12), bg="white")
    batch_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")

    batch_entry = tk.Entry(form, font=("Arial", 12), width=30)
    batch_entry.grid(row=1, column=1, padx=10, pady=10)

    price_label = tk.Label(form, text="Purchase Price", font=("Arial", 12), bg="white")
    price_label.grid(row=2, column=0, padx=10, pady=10, sticky="w")

    price_entry = tk.Entry(form, font=("Arial", 12), width=30)
    price_entry.grid(row=2, column=1, padx=10, pady=10)

    selling_label = tk.Label(form, text="Selling Price", font=("Arial", 12), bg="white")
    selling_label.grid(row=3, column=0, padx=10, pady=10, sticky="w")

    selling_entry = tk.Entry(form, font=("Arial", 12), width=30)
    selling_entry.grid(row=3, column=1, padx=10, pady=10)

    quantity_label = tk.Label(form, text="Quantity", font=("Arial", 12), bg="white")
    quantity_label.grid(row=4, column=0, padx=10, pady=10, sticky="w")

    quantity_entry = tk.Entry(form, font=("Arial", 12), width=30)
    quantity_entry.grid(row=4, column=1, padx=10, pady=10)

    def Save_Purchase():
        Name = name_entry.get().strip()
        Batch = batch_entry.get().strip()
        P_Price = price_entry.get()
        S_price = selling_entry.get()
        Quantity = quantity_entry.get()

        if not Name or not Batch or not P_Price or not S_price or not Quantity:
            messagebox.showwarning("Missing Information", "Please fill in all fields.")
            return

        try:
            P_Price = float(P_Price)
            S_price = float(S_price)
            Quantity = int(Quantity)

            if P_Price <= 0 or S_price <= 0 or Quantity <= 0:
                messagebox.showwarning("Invalid Input", "Prices and quantity must be positive.")
                return

        except ValueError:
            messagebox.showerror("Invalid Input", "Enter valid prices and a whole-number quantity.")
            return

        try:
            with open("../data/medicines.json", "r") as f:
                medicines = json.load(f)

            with open("../data/purchases.json", "r") as f:
                purchases = json.load(f)

            if not isinstance(purchases, list):
                raise ValueError("Purchase history must be a JSON list.")

            medicine_found = False

            for medicine in medicines["Medicines"]:
                if medicine["Batch"].strip().lower() == Batch.lower():
                    medicine["Quantity"] += Quantity
                    medicine_found = True
                    break

            if not medicine_found:
                new_medicine = {
                    "Name": Name,
                    "P_Price": P_Price,
                    "S_price": S_price,
                    "Batch": Batch,
                    "Quantity": Quantity
                }

                medicines["Medicines"].append(new_medicine)

            total = P_Price * Quantity
            purchase_id = "P" + datetime.now().strftime("%Y%m%d%H%M%S%f")
            purchase_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            purchase_record = {
                "Purchase_ID": purchase_id,
                "Name": Name,
                "Batch": Batch,
                "P_Price": P_Price,
                "Quantity": Quantity,
                "Total": total,
                "Date": purchase_date
            }

            purchases.append(purchase_record)

            with open("../data/medicines.json", "w") as f:
                json.dump(medicines, f, indent=4)

            with open("../data/purchases.json", "w") as f:
                json.dump(purchases, f, indent=4)

            messagebox.showinfo("Success", "Purchase saved successfully!")

            name_entry.delete(0, tk.END)
            batch_entry.delete(0, tk.END)
            price_entry.delete(0, tk.END)
            selling_entry.delete(0, tk.END)
            quantity_entry.delete(0, tk.END)

        except FileNotFoundError:
            messagebox.showerror("Error", "A required JSON file was not found.")

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            messagebox.showerror("Error", str(error))

    def Back_To_Dashboard():
        purchase_frame.destroy()
        heading.pack(pady=30)
        dashboard.pack(pady=30)

    save_btn = tk.Button(
        purchase_frame,
        text="Save Purchase",
        font=("Arial", 12),
        width=20,
        command=Save_Purchase
    )
    save_btn.pack(pady=10)

    back_btn = tk.Button(
        purchase_frame,
        text="Back to Dashboard",
        font=("Arial", 12),
        command=Back_To_Dashboard
    )
    back_btn.pack(pady=10)



def Sell_Medicine():
    dashboard.pack_forget()
    heading.pack_forget()

    sales_frame = tk.Frame(root, bg="white")
    sales_frame.pack(fill="both", expand=True)

    sales_heading = tk.Label(
        sales_frame,
        text="Sell Medicine",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#005500"
    )
    sales_heading.pack(pady=20)

    form = tk.Frame(sales_frame, bg="white")
    form.pack(pady=20)

    batch_label = tk.Label(
        form,
        text="Medicine Batch",
        font=("Arial", 12),
        bg="white"
    )
    batch_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")

    batch_entry = tk.Entry(form, font=("Arial", 12), width=30)
    batch_entry.grid(row=0, column=1, padx=10, pady=10)

    quantity_label = tk.Label(
        form,
        text="Quantity to Sell",
        font=("Arial", 12),
        bg="white"
    )
    quantity_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")

    quantity_entry = tk.Entry(form, font=("Arial", 12), width=30)
    quantity_entry.grid(row=1, column=1, padx=10, pady=10)

    def Save_Sale():
        Batch = batch_entry.get().strip()
        Quantity = quantity_entry.get().strip()

        if not Batch or not Quantity:
            messagebox.showwarning("Missing Information", "Please fill in all fields.")
            return

        try:
            Quantity = int(Quantity)

            if Quantity <= 0:
                messagebox.showwarning("Invalid Quantity", "Quantity must be positive.")
                return

            with open("../data/medicines.json", "r") as f:
                medicines = json.load(f)

            with open("../data/sales.json", "r") as f:
                sales = json.load(f)

            if not isinstance(sales, list):
                raise ValueError("Sales history must be a JSON list.")

            medicine_found = False

            for medicine in medicines["Medicines"]:
                if medicine["Batch"].strip().lower() == Batch.lower():
                    medicine_found = True

                    if Quantity > medicine["Quantity"]:
                        messagebox.showwarning(
                            "Insufficient Stock",
                            "Only " + str(medicine["Quantity"]) + " units available."
                        )
                        return

                    medicine["Quantity"] -= Quantity

                    S_price = medicine["S_price"]
                    Total = S_price * Quantity

                    sale_record = {
                        "Sale_ID": "S" + datetime.now().strftime("%Y%m%d%H%M%S%f"),
                        "Name": medicine["Name"],
                        "Batch": medicine["Batch"],
                        "S_price": S_price,
                        "Quantity": Quantity,
                        "Total": Total,
                        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }

                    sales.append(sale_record)
                    break

            if not medicine_found:
                messagebox.showerror("Not Found", "Medicine batch not found.")
                return

            with open("../data/medicines.json", "w") as f:
                json.dump(medicines, f, indent=4)

            with open("../data/sales.json", "w") as f:
                json.dump(sales, f, indent=4)

            messagebox.showinfo("Success", "Sale saved successfully!")

            batch_entry.delete(0, tk.END)
            quantity_entry.delete(0, tk.END)

        except ValueError:
            messagebox.showerror("Invalid Input", "Enter a valid whole number.")

        except (FileNotFoundError, json.JSONDecodeError, KeyError, TypeError) as error:
            messagebox.showerror("Error", str(error))

    def Back_To_Dashboard():
        sales_frame.destroy()
        heading.pack(pady=30)
        dashboard.pack(pady=30)

    save_btn = tk.Button(
        sales_frame,
        text="Save Sale",
        font=("Arial", 12),
        width=20,
        command=Save_Sale
    )
    save_btn.pack(pady=10)

    back_btn = tk.Button(
        sales_frame,
        text="Back to Dashboard",
        font=("Arial", 12),
        command=Back_To_Dashboard
    )
    back_btn.pack(pady=20)

def Display_Reports():
    dashboard.pack_forget()
    heading.pack_forget()

    reports_frame = tk.Frame(root, bg="white")
    reports_frame.pack(fill="both", expand=True)

    reports_heading = tk.Label(
        reports_frame,
        text="Pharmacy Reports",
        font=("Arial", 20, "bold"),
        bg="white",
        fg="#005500"
    )
    reports_heading.pack(pady=25)

    try:
        with open("../data/purchases.json", "r") as f:
            purchases = json.load(f)

        with open("../data/sales.json", "r") as f:
            sales = json.load(f)

        total_purchase = sum(record["Total"] for record in purchases)
        total_sales = sum(record["Total"] for record in sales)

        purchase_count = len(purchases)
        sales_count = len(sales)

        report_text = (
            f"Total Purchase Amount: £{total_purchase:.2f}\n\n"
            f"Total Sales Amount: £{total_sales:.2f}\n\n"
            f"Total Purchase Transactions: {purchase_count}\n\n"
            f"Total Sales Transactions: {sales_count}"
        )

        report_label = tk.Label(
            reports_frame,
            text=report_text,
            font=("Arial", 15),
            bg="white",
            fg="#005500",
            justify="left"
        )
        report_label.pack(pady=30)

    except (FileNotFoundError, json.JSONDecodeError, KeyError, TypeError):
        messagebox.showerror("Error", "Unable to load report data.")

    def Back_To_Dashboard():
        reports_frame.destroy()
        heading.pack(pady=30)
        dashboard.pack(pady=30)

    back_btn = tk.Button(
        reports_frame,
        text="Back to Dashboard",
        font=("Arial", 12),
        command=Back_To_Dashboard
    )
    back_btn.pack(pady=20)




inventory_btn.config(command=Display_Inventory)
purchase_btn.config(command=Purchase_Medicine)
sales_btn.config(command=Sell_Medicine)
reports_btn.config(command=Display_Reports)
root.mainloop()
