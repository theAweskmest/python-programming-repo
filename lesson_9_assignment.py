import locale

locale.setlocale(locale.LC_ALL, "en_US.UTF-8")


def get_income():
    """Prompts the user for their monthly income and validates the input."""
    while True:
        try:
            # Convert input directly to float
            income = float(input("Enter your total income: $"))

            # Raise a ValueError if income is negative
            if income < 0:
                raise ValueError("Income cannot be negative.")

            return income
        except ValueError as e:
            print(f"Invalid input: {e}. Please enter a valid income amount.")


def get_expenses():
    """Prompts the user to enter expenses until they enter 0 to exit."""
    expenses = []
    while True:
        try:
            # Convert input to float
            expense = float(input("Enter an expense amount (or 0 to exit): "))

            if expense == 0:
                break

            # Raise a ValueError if expense is negative
            if expense < 0:
                raise ValueError("Expense cannot be negative.")

            expenses.append(expense)
        except ValueError as e:
            print(f"Invalid input: {e}. Please enter a valid expense amount or 0.")

    return expenses


def main():
    print("Welcome to the Simple Budget Tracker")
    print("-" * 40)

    # Obtain income and expense list
    total_income = get_income()
    expenses = get_expenses()

    # Calculate total expenses
    total_expenses = sum(expenses)
    remaining_budget = total_income - total_expenses

    # Display budget summary
    print("\nBudget Results:")
    print("-" * 40)
    print(f"Total Income: ${total_income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Remaining Budget: ${remaining_budget:.2f}")

    print("\nComplete Expense List")
    print("-" * 40)
    for index, item in enumerate(expenses, start=1):
        formatted_item = locale.currency(item, grouping=True)
        print(f"{index}. {formatted_item}")

    print("\nCompleted by Lincoln Reeves")


if __name__ == "__main__":
    main()
