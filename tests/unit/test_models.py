from datetime import date

from models import Account, Budget, Category, Transaction


def test_create_account():
    account = Account("Checking", "Checking", 12000)

    assert account.account_name == "Checking"
    assert account.account_type == "Checking"
    assert account.balance == 12000
    assert account.account_id is None


def test_default_account_balance():
    account = Account("Savings", "Savings")

    assert account.balance == 0.0


def test_create_category():
    category = Category("Food", "Groceries")

    assert category.category_name == "Food"
    assert category.description == "Groceries"
    assert category.category_id is None


def test_default_category_description():
    category = Category("Food")

    assert category.description == ""


def test_create_budget():
    budget = Budget(1, date(2026, 12, 1), 500)

    assert budget.category_id == 1
    assert budget.budget_month == date(2026, 12, 1)
    assert budget.monthly_limit == 500
    assert budget.budget_id is None


def test_create_transaction():
    transaction = Transaction(
        account_id=1,
        category_id=1,
        amount=100,
        transaction_type="expense",
        description="Groceries",
        transaction_date=date(2026, 12, 2)
    )

    assert transaction.account_id == 1
    assert transaction.category_id == 1
    assert transaction.amount == 100
    assert transaction.transaction_type == "expense"
    assert transaction.description == "Groceries"
    assert transaction.transaction_date == date(2026, 12, 2)
    assert transaction.import_batch_id is None
    assert transaction.transaction_id is None