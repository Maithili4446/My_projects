from tkinter import *
from tkinter import messagebox
from datetime import datetime

# Create main window
root = Tk()
root.title("Personal Expense Tracker")
root.geometry("500x500")

# ===== FUNCTIONS =====

def add_transaction(transaction_type):
    title = title_entry.get()
    amount = amount_entry.get()
    category = category_entry.get()
    date = datetime.now().strftime("%Y-%m-%d")

    if title == "" or amount == "" or category == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    with open("data.txt", "a") as file:
        file.write(f"{transaction_type},{title},{amount},{category},{date}\n")

    messagebox.showinfo("Success", "Transaction Added!")

    title_entry.delete(0, END)
    amount_entry.delete(0, END)
    category_entry.delete(0, END)


def view_transactions():
    try:
        with open("data.txt", "r") as file:
            data = file.readlines()

        output_text.delete("1.0", END)

        for line in data:
            parts = line.strip().split(",")

            if len(parts) != 5:
                continue

            transaction_type, title, amount, category, date = parts

            output_text.insert(END, f"[{transaction_type}] {title} - ₹{amount} | {category} | {date}\n")

    except FileNotFoundError:
        messagebox.showerror("Error", "No transactions found.")


def show_balance():
    total_income = 0
    total_expense = 0

    try:
        with open("data.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")

                if len(parts) != 5:
                    continue

                transaction_type, title, amount, category, date = parts

                if transaction_type == "Income":
                    total_income += float(amount)
                elif transaction_type == "Expense":
                    total_expense += float(amount)

        balance_label.config(
            text=f"Income: ₹{total_income} | Expense: ₹{total_expense} | Balance: ₹{total_income - total_expense}"
        )

    except FileNotFoundError:
        messagebox.showerror("Error", "No transactions found.")


# ===== UI DESIGN =====

root.configure(bg="#f4f6f8")

Label(root, text="Personal Expense Tracker", font=("Arial", 16, "bold"), bg="#f4f6f8").grid(row=0, column=0, columnspan=2, pady=15)

Label(root, text="Title", bg="#f4f6f8").grid(row=1, column=0, pady=5, sticky="e")
title_entry = Entry(root, width=25)
title_entry.grid(row=1, column=1, pady=5)

Label(root, text="Amount", bg="#f4f6f8").grid(row=2, column=0, pady=5, sticky="e")
amount_entry = Entry(root, width=25)
amount_entry.grid(row=2, column=1, pady=5)

Label(root, text="Category", bg="#f4f6f8").grid(row=3, column=0, pady=5, sticky="e")
category_entry = Entry(root, width=25)
category_entry.grid(row=3, column=1, pady=5)

Button(root, text="Add Income", width=15, command=lambda: add_transaction("Income")).grid(row=4, column=0, pady=10)
Button(root, text="Add Expense", width=15, command=lambda: add_transaction("Expense")).grid(row=4, column=1, pady=10)

Button(root, text="View Transactions", width=15, command=view_transactions).grid(row=5, column=0, pady=5)
Button(root, text="Show Balance", width=15, command=show_balance).grid(row=5, column=1, pady=5)

output_text = Text(root, height=10, width=55)
output_text.grid(row=6, column=0, columnspan=2, pady=15)

balance_label = Label(root, text="", font=("Arial", 10, "bold"), bg="#f4f6f8")
balance_label.grid(row=7, column=0, columnspan=2)


root.mainloop()