import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# -----------------------------------
# Create CSV File
# -----------------------------------
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Date", "Category", "Amount", "Description"])


# -----------------------------------
# Generate Next ID
# -----------------------------------
def get_next_id():
    with open(FILE_NAME, "r", newline="") as file:
        reader = list(csv.reader(file))

    if len(reader) == 1:
        return 1

    last_id = int(reader[-1][0])
    return last_id + 1


# -----------------------------------
# Add Expense
# -----------------------------------
def add_expense():

    print("\n========== ADD EXPENSE ==========")

    expense_id = get_next_id()

    while True:
        category = input("Enter Category : ").strip()

        if category == "":
            print("Category cannot be empty.")
        else:
            break

    while True:
        try:
            amount = float(input("Enter Amount : ₹"))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                break

        except ValueError:
            print("Please enter a valid amount.")

    description = input("Enter Description : ").strip()

    current_date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            expense_id,
            current_date,
            category.title(),
            amount,
            description
        ])

    print("\nExpense Added Successfully.")
    print(f"Expense ID : {expense_id}")


# -----------------------------------
# View All Expenses
# -----------------------------------
def view_expenses():

    print("\n============== ALL EXPENSES ==============")

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) == 1:
        print("No expense records found.")
        return

    print("{:<5} {:<12} {:<15} {:<10} {}".format(
        "ID", "Date", "Category", "Amount", "Description"))

    print("-" * 65)

    for row in rows[1:]:
        print("{:<5} {:<12} {:<15} ₹{:<9} {}".format(
            row[0],
            row[1],
            row[2],
            row[3],
            row[4]
        ))
        # -----------------------------------
# Search by Category
# -----------------------------------
def search_category():

    category = input("\nEnter Category to Search : ").strip().title()

    found = False

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        print("\nSearch Result")
        print("-" * 65)

        for row in reader:

            if row["Category"] == category:

                print(
                    f"{row['ID']} | {row['Date']} | {row['Category']} | ₹{row['Amount']} | {row['Description']}"
                )

                found = True

    if not found:
        print("No matching expense found.")


# -----------------------------------
# Monthly Summary
# -----------------------------------
def monthly_summary():

    month = input("\nEnter Month (YYYY-MM) : ").strip()

    total = 0

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row["Date"].startswith(month):
                total += float(row["Amount"])

    print(f"\nTotal Expense for {month} : ₹{total:.2f}")


# -----------------------------------
# Delete Expense by ID
# -----------------------------------
def delete_expense():

    delete_id = input("\nEnter Expense ID : ").strip()

    with open(FILE_NAME, "r", newline="") as file:
        rows = list(csv.reader(file))

    updated_rows = [rows[0]]
    deleted = False

    for row in rows[1:]:

        if row[0] == delete_id:
            deleted = True
            continue

        updated_rows.append(row)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(updated_rows)

    if deleted:
        print("Expense deleted successfully.")
    else:
        print("Expense ID not found.")


# -----------------------------------
# Menu
# -----------------------------------
def menu():

    print("\n" + "=" * 40)
    print("       EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search by Category")
    print("4. Monthly Summary")
    print("5. Delete Expense by ID")
    print("6. Exit")
    print("=" * 40)


# -----------------------------------
# Main Program
# -----------------------------------
create_file()

while True:

    menu()

    choice = input("Enter your choice : ").strip()

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        search_category()

    elif choice == "4":
        monthly_summary()

    elif choice == "5":
        delete_expense()

    elif choice == "6":
        print("\nThank you for using Expense Tracker.")
        break

    else:
        print("Invalid choice! Please try again.")