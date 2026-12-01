# Week 4 Mini Project: Expense Tracker (saves data to a CSV file)
import csv
import os
import calendar
from datetime import datetime

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount"]

SAMPLE_DATA = [
    ("2026-11-01", "Food", 250), ("2026-11-02", "Transport", 120),
    ("2026-11-03", "Books", 450), ("2026-11-05", "Food", 180),
    ("2026-11-06", "Entertainment", 300), ("2026-11-08", "Transport", 90),
    ("2026-11-09", "Food", 220), ("2026-11-11", "Internet", 399),
    ("2026-11-12", "Shopping", 1200), ("2026-11-14", "Food", 160),
    ("2026-11-16", "Transport", 150), ("2026-11-18", "Books", 350),
    ("2026-11-20", "Entertainment", 250), ("2026-11-23", "Food", 300),
    ("2026-11-27", "Shopping", 800),
]


def load_expenses():
    expenses = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, newline="") as file:
            for row in csv.DictReader(file):
                expenses.append({"date": row["date"],
                                 "category": row["category"],
                                 "amount": float(row["amount"])})
    return expenses


def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ")
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Expense not added.")
        return
    category = input("Enter category: ").strip().title()
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Expense not added.")
        return
    if amount <= 0:
        print("Amount must be greater than zero.")
        return
    expenses.append({"date": date, "category": category, "amount": amount})
    save_expenses(expenses)
    print("Expense added and saved.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("No.  Date        Category        Amount")
    for number, e in enumerate(expenses, start=1):
        print(f"{number:<4} {e['date']}  {e['category']:<14} {e['amount']:>8.2f}")


def category_totals(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals


def show_category_totals(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("Total spent per category:")
    for category, total in category_totals(expenses).items():
        print(f"  {category:<14} {total:>8.2f}")


def monthly_summary(expenses):
    month = input("Enter month (YYYY-MM): ")
    try:
        days = calendar.monthrange(int(month[:4]), int(month[5:7]))[1]
    except (ValueError, calendar.IllegalMonthError):
        print("Invalid month.")
        return
    monthly = [e for e in expenses if e["date"].startswith(month)]
    if not monthly:
        print("No expenses found for", month)
        return
    total = sum(e["amount"] for e in monthly)
    totals = category_totals(monthly)
    highest = max(totals, key=totals.get)
    print("Summary for", month)
    print("Total spent:", round(total, 2))
    print("Highest category:", highest, "-", round(totals[highest], 2))
    print("Average per day:", round(total / days, 2), "(over", days, "days)")


def load_sample_data(expenses):
    added = 0
    for date, category, amount in SAMPLE_DATA:
        item = {"date": date, "category": category, "amount": float(amount)}
        if item not in expenses:
            expenses.append(item)
            added += 1
    save_expenses(expenses)
    print(added, "sample expenses added.")


expenses = load_expenses()
print("Loaded", len(expenses), "saved expenses.")

while True:
    print("--- Expense Tracker ---")
    print("1.Add 2.View 3.Totals 4.Summary 5.Sample 6.Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        show_category_totals(expenses)
    elif choice == "4":
        monthly_summary(expenses)
    elif choice == "5":
        load_sample_data(expenses)
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1-6.")
