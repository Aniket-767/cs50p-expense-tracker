import csv
from datetime import date

CSV_FILE = "expenses.csv"

FIELDNAMES = ["type", "amount", "category", "description", "date"]

transactions = []


# Save transactions to CSV
def save_transactions():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=FIELDNAMES
        )

        writer.writeheader()
        writer.writerows(transactions)


# Load transactions from CSV
def load_transactions():
    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                if not row.get("date"):
                    row["date"] = ""
                transactions.append(row)

    except FileNotFoundError:
        pass


def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: ₹"))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                return amount

        except ValueError:
            print("Invalid input! Please enter a numeric amount.")


def get_non_empty_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty. Please try again.")

# Add income


def add_income():
    print("\n--- Add Income ---")

    amount = get_amount()
    category = get_non_empty_input("Enter category: ")
    description = get_non_empty_input("Enter description: ")

    transaction = {
        "type": "Income",
        "amount": amount,
        "category": category,
        "description": description,
        "date": str(date.today())
    }

    transactions.append(transaction)
    save_transactions()

    print("Income saved successfully!")


# Add expense
def add_expense():
    print("\n--- Add Expense ---")

    amount = get_amount()
    category = input("Enter category: ")
    description = input("Enter description: ")

    transaction = {
        "type": "Expense",
        "amount": amount,
        "category": category,
        "description": description,
        "date": str(date.today())
    }

    transactions.append(transaction)
    save_transactions()

    print("Expense saved successfully!")


# View transactions
def view_transactions():
    print("\n--- All Transactions ---")

    if not transactions:
        print("No transactions found.")
        return

    print("-" * 65)
    print(f"{'No.':<5}{'Type':<12}{'Category':<15}{'Amount':>12}  Description")
    print("-" * 65)

    for number, transaction in enumerate(transactions, start=1):
        print(
            f"{number:<5}"
            f"{transaction['type']:<12}"
            f"{transaction['category']:<15}"
            f"₹{transaction['amount']:>10.2f}  "
            f"{transaction['description']}"
        )

    print("-" * 65)


def monthly_summary():

    selected_month = input("Enter month (YYYY-MM): ")

    total_income = 0
    total_expenses = 0

    for transaction in transactions:

        if transaction.get("date", "").startswith(selected_month):

            if transaction["type"] == "Income":
                total_income += transaction["amount"]

            elif transaction["type"] == "Expense":
                total_expenses += transaction["amount"]

    balance = calculate_balance(total_income, total_expenses)

    print("\n--- Monthly Summary ---")
    print(f"Month: {selected_month}")
    print(f"Total Income: ₹{total_income:.2f}")
    print(f"Total Expenses: ₹{total_expenses:.2f}")
    print(f"Remaining Balance: ₹{balance:.2f}")


def find_transactions(transactions, keyword):
    keyword = keyword.lower()

    results = []

    for transaction in transactions:
        category = transaction["category"].lower()
        description = transaction["description"].lower()

        if keyword in category or keyword in description:
            results.append(transaction)

    return results


def search_transactions():
    keyword = input("Enter category or description to search: ")

    results = find_transactions(transactions, keyword)

    print("\n--- Search Results ---")

    if not results:
        print("No matching transactions found.")
        return

    for transaction in results:
        print(f"Type: {transaction['type']}")
        print(f"Category: {transaction['category']}")
        print(f"Amount: ₹{transaction['amount']:.2f}")
        print(f"Description: {transaction['description']}")
        print(f"Date: {transaction.get('date', 'Unknown')}")
        print("-" * 40)


def delete_transaction():

    view_transactions()

    if not transactions:
        return

    try:
        number = int(input("\nEnter transaction number to delete: "))

        if 1 <= number <= len(transactions):

            deleted = transactions.pop(number - 1)

            save_transactions()

            print("\nTransaction deleted successfully!")
            print(f"Deleted: {deleted['category']} - ₹{deleted['amount']:.2f}")

        else:
            print("Invalid transaction number.")

    except ValueError:
        print("Please enter a valid number.")


def calculate_balance(total_income, total_expenses):
    return total_income - total_expenses


# Main menu
def main():
    load_transactions()

    while True:
        print("\n================================")
        print("       EXPENSE TRACKER")
        print("================================")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Monthly Summary")
        print("5. Search Transactions")
        print("6. Delete Transaction")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            view_transactions()

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            search_transactions()

        elif choice == "6":
            delete_transaction()

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
