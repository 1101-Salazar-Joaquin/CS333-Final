from datetime import datetime

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from models import Account, Budget, Category, Transaction
from report_service import ReportService
from repositories import (
    AccountRepository,
    BudgetRepository,
    CategoryRepository,
    DatabaseClearRepository,
    TransactionRepository,
)

console = Console()


def money_input(prompt):
    while True:
        try:
            value = input(prompt).replace(",", "").replace("$", "").strip()
            return float(value)
        except ValueError:
            print("Invalid amount. Please enter a valid number.")


class FinanceTrackerApp:
    def __init__(self):
        self.account_repo = AccountRepository()
        self.category_repo = CategoryRepository()
        self.budget_repo = BudgetRepository()
        self.transaction_repo = TransactionRepository()
        self.clear_repo = DatabaseClearRepository()
        self.report_service = ReportService()

    def run(self):
        while True:
            console.print(Panel.fit("Personal Finance Tracker 3.0", style="bold green"))
            console.print("1. Add Account")
            console.print("2. Add Category")
            console.print("3. Add Transaction")
            console.print("4. Set Monthly Budget")
            console.print("5. View Accounts")
            console.print("6. View Transactions")
            console.print("7. Spending by Category Report")
            console.print("8. Monthly Summary Report")
            console.print("9. Budget Remaining Report")
            console.print("10. Clear All Transactions")
            console.print("11. Clear All Accounts")
            console.print("12. Clear Entire Database")
            console.print("0. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_account()
            elif choice == "2":
                self.add_category()
            elif choice == "3":
                self.add_transaction()
            elif choice == "4":
                self.set_budget()
            elif choice == "5":
                self.view_accounts()
            elif choice == "6":
                self.view_transactions()
            elif choice == "7":
                self.show_spending_by_category()
            elif choice == "8":
                self.show_monthly_summary()
            elif choice == "9":
                self.show_budget_remaining()
            elif choice == "10":
                self.clear_transactions()
            elif choice == "11":
                self.clear_accounts()
            elif choice == "12":
                self.clear_everything()
            elif choice == "0":
                console.print("Goodbye!")
                break
            else:
                console.print("Invalid option.", style="bold red")

    def add_account(self):
        name = input("Account name: ")
        account_type = input("Account type: ")
        balance = money_input("Starting balance: ")

        account_id = self.account_repo.create(
            Account(name, account_type, balance)
        )

        console.print(f"Account created with ID {account_id}", style="green")

    def add_category(self):
        name = input("Category name: ")
        description = input("Description: ")

        category_id = self.category_repo.create(
            Category(name, description)
        )

        console.print(f"Category created with ID {category_id}", style="green")

    def add_transaction(self):
        self.view_accounts()
        account_id = int(input("Account ID: "))

        self.view_categories()
        category_id = int(input("Category ID: "))

        amount = money_input("Amount: ")
        transaction_type = input("Type income/expense: ").lower()
        description = input("Description: ")
        date_text = input("Date YYYY-MM-DD: ")

        transaction_date = datetime.strptime(date_text, "%Y-%m-%d").date()

        transaction = Transaction(
            account_id=account_id,
            category_id=category_id,
            amount=amount,
            transaction_type=transaction_type,
            description=description,
            transaction_date=transaction_date
        )

        transaction_id = self.transaction_repo.create(transaction)

        console.print(f"Transaction created with ID {transaction_id}", style="green")

    def set_budget(self):
        self.view_categories()

        category_id = int(input("Category ID: "))
        month_text = input("Budget month YYYY-MM-01: ")
        budget_month = datetime.strptime(month_text, "%Y-%m-%d").date()
        monthly_limit = money_input("Monthly budget limit: ")

        budget_id = self.budget_repo.create(
            Budget(category_id, budget_month, monthly_limit)
        )

        console.print(f"Budget saved with ID {budget_id}", style="green")

    def view_accounts(self):
        rows = self.account_repo.get_all()

        table = Table(title="Accounts")
        table.add_column("ID")
        table.add_column("Name")
        table.add_column("Type")
        table.add_column("Balance")

        for row in rows:
            table.add_row(
                str(row[0]),
                row[1],
                row[2],
                f"${row[3]:,.2f}"
            )

        console.print(table)

    def view_categories(self):
        rows = self.category_repo.get_all()

        table = Table(title="Categories")
        table.add_column("ID")
        table.add_column("Name")
        table.add_column("Description")

        for row in rows:
            table.add_row(
                str(row[0]),
                row[1],
                row[2] or ""
            )

        console.print(table)

    def view_transactions(self):
        rows = self.transaction_repo.get_all()

        table = Table(title="Transactions")
        table.add_column("ID")
        table.add_column("Account")
        table.add_column("Category")
        table.add_column("Amount")
        table.add_column("Type")
        table.add_column("Description")
        table.add_column("Date")

        for row in rows:
            table.add_row(
                str(row[0]),
                row[1],
                row[2],
                f"${row[3]:,.2f}",
                row[4],
                row[5] or "",
                str(row[6])
            )

        console.print(table)

    def show_spending_by_category(self):
        rows = self.report_service.spending_by_category()

        table = Table(title="Spending by Category")
        table.add_column("Category")
        table.add_column("Total Spent")

        for row in rows:
            table.add_row(
                row[0],
                f"${row[1]:,.2f}"
            )

        console.print(table)

    def show_monthly_summary(self):
        rows = self.report_service.monthly_summary()

        table = Table(title="Monthly Summary")
        table.add_column("Month")
        table.add_column("Income")
        table.add_column("Expenses")
        table.add_column("Net Total")

        for row in rows:
            table.add_row(
                str(row[0]),
                f"${row[1]:,.2f}",
                f"${row[2]:,.2f}",
                f"${row[3]:,.2f}"
            )

        console.print(table)

    def show_budget_remaining(self):
        rows = self.report_service.budget_remaining()

        table = Table(title="Budget Remaining")
        table.add_column("Category")
        table.add_column("Month")
        table.add_column("Limit")
        table.add_column("Spent")
        table.add_column("Remaining")

        for row in rows:
            table.add_row(
                row[0],
                str(row[1]),
                f"${row[2]:,.2f}",
                f"${row[3]:,.2f}",
                f"${row[4]:,.2f}"
            )

        console.print(table)

    def clear_transactions(self):
        confirm = input("Delete ALL transactions? Type yes to confirm: ")

        if confirm.lower() == "yes":
            self.transaction_repo.clear_all()
            console.print("All transactions deleted.", style="bold red")
        else:
            console.print("Canceled.", style="yellow")

    def clear_accounts(self):
        confirm = input("Delete ALL accounts? This also requires no transactions. Type yes to confirm: ")

        if confirm.lower() == "yes":
            self.account_repo.clear_all()
            console.print("All accounts deleted.", style="bold red")
        else:
            console.print("Canceled.", style="yellow")

    def clear_everything(self):
        confirm = input("Delete ALL accounts, transactions, categories, budgets, and imports? Type yes to confirm: ")

        if confirm.lower() == "yes":
            self.clear_repo.clear_everything()
            console.print("Entire database cleared.", style="bold red")
        else:
            console.print("Canceled.", style="yellow")


if __name__ == "__main__":
    app = FinanceTrackerApp()
    app.run()