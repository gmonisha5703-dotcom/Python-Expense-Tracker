expenses = []

def add_expense():
    date = input("Enter Date: ")
    category = input("Enter Expense Category: ")
    amount = float(input("Enter Amount: "))
    description = input("Enter Description: ")

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)
    print("Expense Added Successfully!")


def view_expenses():
    if not expenses:
        print("No Expenses Found!")
    else:
        print("\n===== EXPENSE DETAILS =====")

        for expense in expenses:
            print("Date:", expense["date"])
            print("Category:", expense["category"])
            print("Amount: Rs.", expense["amount"])
            print("Description:", expense["description"])
            print("------------------------")


def calculate_total():
    total = sum(expense["amount"] for expense in expenses)
    print("Total Expenses: Rs.", total)


def search_expense():
    category = input("Enter Category to Search: ")
    found = False

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            print(expense)
            found = True

    if not found:
        print("Expense Not Found!")


def delete_expense():
    category = input("Enter Category to Delete: ")

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            expenses.remove(expense)
            print("Expense Deleted Successfully!")
            return

    print("Expense Not Found!")


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total")
        print("4. Search Expense")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            calculate_total()
        elif choice == "4":
            search_expense()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Thank You!")
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()
