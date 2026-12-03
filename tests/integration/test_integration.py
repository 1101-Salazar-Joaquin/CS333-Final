from datetime import date

from models import Account, Budget, Category, Transaction
from report_service import ReportService
from repositories import (
    AccountRepository,
    BudgetRepository,
    CategoryRepository,
    TransactionRepository,
)

# Integration Test 1
# Create and retrieve an account

def test_create_and_retrieve_account():
    repo = AccountRepository()

    account_id = repo.create(
        Account("Checking", "Checking", 12000)
    )

    accounts = repo.get_all()

    assert len(accounts) == 1
    assert accounts[0][0] == account_id
    assert accounts[0][1] == "Checking"
    assert accounts[0][2] == "Checking"
    assert accounts[0][3] == 12000


# Integration Test 2
# Create and retrieve a category

def test_create_and_retrieve_category():
    repo = CategoryRepository()

    category_id = repo.create(
        Category("Food", "Groceries")
    )

    categories = repo.get_all()

    assert len(categories) == 1
    assert categories[0][0] == category_id
    assert categories[0][1] == "Food"
    assert categories[0][2] == "Groceries"


# Integration Test 3
# Create a transaction using an account and category

def test_create_and_retrieve_transaction():
    account_repo = AccountRepository()
    category_repo = CategoryRepository()
    transaction_repo = TransactionRepository()

    account_id = account_repo.create(
        Account("Checking", "Checking", 1000)
    )

    category_id = category_repo.create(
        Category("Food", "Groceries")
    )

    transaction_id = transaction_repo.create(
        Transaction(
            account_id,
            category_id,
            100,
            "expense",
            "Groceries",
            date(2026, 12, 2)
        )
    )

    transactions = transaction_repo.get_all()

    assert len(transactions) == 1
    assert transactions[0][0] == transaction_id
    assert transactions[0][1] == "Checking"
    assert transactions[0][2] == "Food"
    assert transactions[0][3] == 100
    assert transactions[0][4] == "expense"


# Integration Test 4
# Create and update a budget

def test_create_and_update_budget():
    category_repo = CategoryRepository()
    budget_repo = BudgetRepository()

    category_id = category_repo.create(
        Category("Food", "Groceries")
    )

    budget_id = budget_repo.create(
        Budget(category_id, date(2026, 12, 1), 500)
    )

    updated_id = budget_repo.create(
        Budget(category_id, date(2026, 12, 1), 750)
    )

    budgets = budget_repo.get_all()

    assert budget_id == updated_id
    assert len(budgets) == 1
    assert budgets[0][3] == 750


# Integration Test 5
# Generate spending by category

def test_spending_by_category():
    account_repo = AccountRepository()
    category_repo = CategoryRepository()
    transaction_repo = TransactionRepository()
    report_service = ReportService()

    account_id = account_repo.create(
        Account("Checking", "Checking", 1000)
    )

    category_id = category_repo.create(
        Category("Food")
    )

    transaction_repo.create(
        Transaction(
            account_id, category_id, 100,
            "expense", "Groceries",
            date(2026, 12, 1)
        )
    )

    transaction_repo.create(
        Transaction(
            account_id, category_id, 150,
            "expense", "Restaurant",
            date(2026, 12, 2)
        )
    )

    report = report_service.spending_by_category()

    assert len(report) == 1
    assert report[0][0] == "Food"
    assert report[0][1] == 250


# Integration Test 6
# Generate monthly financial summary

def test_monthly_summary():
    account_repo = AccountRepository()
    category_repo = CategoryRepository()
    transaction_repo = TransactionRepository()
    report_service = ReportService()

    account_id = account_repo.create(
        Account("Checking", "Checking", 0)
    )

    category_id = category_repo.create(
        Category("General")
    )

    transaction_repo.create(
        Transaction(
            account_id, category_id, 3000,
            "income", "Paycheck",
            date(2026, 12, 1)
        )
    )

    transaction_repo.create(
        Transaction(
            account_id, category_id, 1000,
            "expense", "Bills",
            date(2026, 12, 2)
        )
    )

    report = report_service.monthly_summary()

    assert len(report) == 1
    assert report[0][0] == date(2026, 12, 1)
    assert report[0][1] == 3000
    assert report[0][2] == 1000
    assert report[0][3] == 2000


# Integration Test 7
# Calculate remaining budget

def test_budget_remaining():
    account_repo = AccountRepository()
    category_repo = CategoryRepository()
    budget_repo = BudgetRepository()
    transaction_repo = TransactionRepository()
    report_service = ReportService()

    account_id = account_repo.create(
        Account("Checking", "Checking", 1000)
    )

    category_id = category_repo.create(
        Category("Food")
    )

    budget_repo.create(
        Budget(category_id, date(2026, 12, 1), 500)
    )

    transaction_repo.create(
        Transaction(
            account_id, category_id, 200,
            "expense", "Groceries",
            date(2026, 12, 2)
        )
    )

    report = report_service.budget_remaining()

    assert len(report) == 1
    assert report[0][0] == "Food"
    assert report[0][2] == 500
    assert report[0][3] == 200
    assert report[0][4] == 300