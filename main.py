from expense import Expense
from expense_manager import ExpenseManager


def main():
    expenses = [
        Expense("Groceries", 5000, "Food"),
        Expense("Electricity Bill", 2000, "Utilities"),
        Expense("Restaurant", 3000, "Food"),
        Expense("Internet", 1500, "Utilities"),
    ]

    manager = ExpenseManager(expenses, monthly_budget=10000)

    print("Total Spent:", manager.total_spent())

    highest = manager.highest_expense()
    print("Highest Expense:", highest.title, "-", highest.amount)

    print("Expenses by Category:")
    for category, amount in manager.group_by_category().items():
        print(category, ":", amount)

    if manager.is_budget_exceeded():
        print("Warning: Budget Exceeded!")
    else:
        print("Within Budget.")


if __name__ == "__main__":
    main()