from datetime import datetime


def menu():
    print("\n==== Personal Expense Tracker ====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Delete Transaction")
    print("5. Show Balance")
    print("6. Exit")


def add_transaction(transaction_type):
    title = input("Enter title: ")
    amount = input("Enter amount: ")
    category = input("Enter category (Food/Travel/Rent/Other/Job): ")

    date = datetime.now().strftime("%Y-%m-%d")

    with open("data.txt", "a") as file:
        file.write(f"{transaction_type},{title},{amount},{category},{date}\n")

    print("Transaction added successfully!")


def view_transactions():
    try:
        with open("data.txt", "r") as file:
            data = file.readlines()

        if not data:
            print("No transactions found.")
            return

        print("\n--- Transactions ---")

        valid_index = 1
        for line in data:
            parts = line.strip().split(",")

            if len(parts) != 5:
                continue

            transaction_type, title, amount, category, date = parts

            print(f"{valid_index}. [{transaction_type}] {title} - ₹{amount} | Category: {category} | Date: {date}")
            valid_index += 1

    except FileNotFoundError:
        print("No transactions found.")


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

        balance = total_income - total_expense

        print("\n----- Balance Summary -----")
        print(f"Total Income: ₹{total_income}")
        print(f"Total Expense: ₹{total_expense}")
        print(f"Current Balance: ₹{balance}")

    except FileNotFoundError:
        print("No transactions found.")


def delete_transaction():
    try:
        with open("data.txt", "r") as file:
            data = file.readlines()

        if not data:
            print("No transactions to delete.")
            return

        print("\n--- Transactions ---")

        valid_transactions = []
        for line in data:
            parts = line.strip().split(",")

            if len(parts) != 5:
                continue

            valid_transactions.append(line)

        for index, line in enumerate(valid_transactions, start=1):
            parts = line.strip().split(",")
            transaction_type, title, amount, category, date = parts
            print(f"{index}. [{transaction_type}] {title} - ₹{amount} | {category} | {date}")

        choice = int(input("Enter transaction number to delete: "))

        if 1 <= choice <= len(valid_transactions):
            deleted_line = valid_transactions.pop(choice - 1)

            with open("data.txt", "w") as file:
                file.writelines(valid_transactions)

            print("Transaction deleted successfully!")
        else:
            print("Invalid transaction number.")

    except FileNotFoundError:
        print("No transactions found.")
    except ValueError:
        print("Please enter a valid number.")


# MAIN LOOP
while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_transaction("Income")

    elif choice == "2":
        add_transaction("Expense")

    elif choice == "3":
        view_transactions()

    elif choice == "4":
        delete_transaction()

    elif choice == "5":
        show_balance()

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice! Try again.")