# Expense Tracker Plus
# Add expense with amount and category
# Show total expenses
# Category wise summary
# Save expense data in CSV file
# Creative feature: budget alert
import csv
import os

FILE_NAME = "expenses.csv"
budget = 1000

def add_expense():
    amount = float(input("Enter expense amount: "))
    category = input("Enter category: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category])

    print("Expense added successfully!")

    total = calculate_total()
    if total > budget:
        print("Warning: You crossed your budget limit!")

def calculate_total():
    total = 0

    if not os.path.exists(FILE_NAME):
        return total

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if row:
                total += float(row[0])

    return total

def show_total():
    total = calculate_total()
    print(f"Total Expenses: Rs.{total}")

def category_summary():
    summary = {}

    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            if row:
                amount = float(row[0])
                category = row[1]

                if category in summary:
                    summary[category] += amount
                else:
                    summary[category] = amount

    print("\n--- Category Wise Summary ---")
    for category, amount in summary.items():
        print(f"{category}: Rs.{amount}")

def set_budget():
    global budget
    budget = float(input("Enter your budget limit: "))
    print(f"Budget set to Rs.{budget}")

def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    print("\n--- All Expenses ---")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for i, row in enumerate(reader, start=1):
            if row:
                print(f"{i}. Rs.{row[0]} - {row[1]}")

def menu():
    while True:
        print("\n--- Expense Tracker Plus ---")
        print("1. Add Expense")
        print("2. Show Total Expenses")
        print("3. Category Wise Summary")
        print("4. View All Expenses")
        print("5. Set Budget")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_total()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            view_expenses()
        elif choice == "5":
            set_budget()
        elif choice == "6":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")

menu()