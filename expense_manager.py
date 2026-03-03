from collections import defaultdict

class ExpenseManager:
    def __init__(self, expenses, monthly_budget):
        self.expenses = expenses
        self.monthly_budget = monthly_budget

    def total_spent(self):
        return sum(exp.amount for exp in self.expenses)

    def highest_expense(self):
        return max(self.expenses, key=lambda x: x.amount)

    def group_by_category(self):
        grouped = defaultdict(float)
        for exp in self.expenses:
            grouped[exp.category] += exp.amount
        return dict(grouped)

    def is_budget_exceeded(self):
        return self.total_spent() > self.monthly_budget