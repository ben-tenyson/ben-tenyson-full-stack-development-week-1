# Expense Tracker Program

# List to store expenses as tuples (description, amount)
expenses = []

def add_expense():
    """Function to add an expense with validation."""
    try:
        description = input("Enter expense description: ").strip()
        if not description:
            print("Description cannot be empty.")
            return
        amount = float(input("Enter expense amount: "))
        if amount <= 0:
            print("Amount must be a positive number.")
            return
        expenses.append((description, amount))
        print("Expense added successfully!")
    except ValueError:
        print("Invalid amount. Please enter a valid number.")

def view_expenses():
    """Function to display all expenses."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\nAll Expenses:")
    for desc, amt in expenses:
        print(f"- {desc}: ${amt:.2f}")

def calculate_total():
    """Function to calculate and display the total of all expenses."""
    total = sum(amt for _, amt in expenses)
    print(f"\nTotal spent: ${total:.2f}")

def main():
    """Main menu-driven interface."""
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Spent")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            calculate_total()
        elif choice == '4':
            print("Exiting Expense Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")

if __name__ == "__main__":
    main()
