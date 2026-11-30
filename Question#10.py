# Task 10: Expense Tracker
# Topics: Lists, Dictionaries, Loops & Functions
# Store each expense as a dictionary containing category and amount, inside a list. Write separate functions
# to add an expense, calculate total spending, show spending by category, and display all expenses. Use a
# menu loop.



expenses = []



def add_expense():
    category = input("Enter expense category: ").strip().capitalize()
    amount = float(input("Enter expense amount: "))

    expense = {
        "category": category,
        "amount": amount
    }

    expenses.append(expense)

    print("Expense added successfully!")


def calculate_total():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total


def spending_by_category():
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    print("\n===== Spending By Category =====")

    if not category_totals:
        print("No expenses found!")
    else:
        for category, total in category_totals.items():
            print(f"{category}: Rs. {total}")



def display_expenses():
    print("\n===== All Expenses =====")

    if not expenses:
        print("No expenses found!")
        return

    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. Category: {expense['category']}")
        print(f"   Amount: Rs. {expense['amount']}")



while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. Calculate Total Spending")
    print("3. Spending By Category")
    print("4. Display All Expenses")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        total = calculate_total()
        print("Total Spending: Rs.", total)

    elif choice == "3":
        spending_by_category()

    elif choice == "4":
        display_expenses()

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please select 1-5.")
