from datetime import date
from unittest.mock import patch

import pytest

from main import FinanceTrackerApp, money_input


@pytest.fixture
def app():
    with patch("main.AccountRepository"), \
         patch("main.CategoryRepository"), \
         patch("main.BudgetRepository"), \
         patch("main.TransactionRepository"), \
         patch("main.DatabaseClearRepository"), \
         patch("main.ReportService"):

        yield FinanceTrackerApp()


# Money Input Tests

@pytest.mark.parametrize("value, expected", [
    ("12000", 12000),
    ("12,000", 12000),
    ("$12000", 12000),
    ("$12,000.50", 12000.50),
    ("0", 0),
    ("25.50", 25.50)
])
def test_money_input(value, expected):
    with patch("builtins.input", return_value=value):
        assert money_input("Amount: ") == expected


def test_invalid_money_input():
    with patch("builtins.input", side_effect=["abc", "100"]):
        assert money_input("Amount: ") == 100


# Account Tests

def test_add_account(app):
    app.account_repo.create.return_value = 1

    with patch("builtins.input", side_effect=[
        "Checking", "Checking", "$12000"
    ]):
        app.add_account()

    account = app.account_repo.create.call_args.args[0]

    assert account.account_name == "Checking"
    assert account.account_type == "Checking"
    assert account.balance == 12000


def test_view_accounts(app, capsys):
    app.account_repo.get_all.return_value = [
        (1, "Checking", "Checking", 12000)
    ]

    app.view_accounts()

    assert "Checking" in capsys.readouterr().out
    app.account_repo.get_all.assert_called_once()


# Category Tests

def test_add_category(app):
    app.category_repo.create.return_value = 1

    with patch("builtins.input", side_effect=[
        "Food", "Groceries"
    ]):
        app.add_category()

    category = app.category_repo.create.call_args.args[0]

    assert category.category_name == "Food"
    assert category.description == "Groceries"


def test_view_categories(app, capsys):
    app.category_repo.get_all.return_value = [
        (1, "Food", "Groceries")
    ]

    app.view_categories()

    assert "Food" in capsys.readouterr().out


# Transaction Tests

def test_add_transaction(app):
    app.transaction_repo.create.return_value = 1

    with patch.object(app, "view_accounts"), \
         patch.object(app, "view_categories"), \
         patch("builtins.input", side_effect=[
             "1", "1", "100", "expense",
             "Groceries", "2026-12-02"
         ]):

        app.add_transaction()

    transaction = app.transaction_repo.create.call_args.args[0]

    assert transaction.account_id == 1
    assert transaction.category_id == 1
    assert transaction.amount == 100
    assert transaction.transaction_type == "expense"
    assert transaction.description == "Groceries"
    assert transaction.transaction_date == date(2026, 12, 2)


def test_view_transactions(app, capsys):
    app.transaction_repo.get_all.return_value = [
        (1, "Checking", "Food", 100,
         "expense", "Groceries", date(2026, 12, 2))
    ]

    app.view_transactions()

    assert "Groceries" in capsys.readouterr().out


# Budget Tests

def test_set_budget(app):
    app.budget_repo.create.return_value = 1

    with patch.object(app, "view_categories"), \
         patch("builtins.input", side_effect=[
             "1", "2026-12-01", "500"
         ]):

        app.set_budget()

    budget = app.budget_repo.create.call_args.args[0]

    assert budget.category_id == 1
    assert budget.budget_month == date(2026, 12, 1)
    assert budget.monthly_limit == 500


# Report Tests

def test_show_spending_by_category(app, capsys):
    app.report_service.spending_by_category.return_value = [
        ("Food", 250)
    ]

    app.show_spending_by_category()

    assert "$250.00" in capsys.readouterr().out


def test_show_monthly_summary(app, capsys):
    app.report_service.monthly_summary.return_value = [
        (date(2026, 12, 1), 3000, 1000, 2000)
    ]

    app.show_monthly_summary()

    assert "$2,000.00" in capsys.readouterr().out


def test_show_budget_remaining(app, capsys):
    app.report_service.budget_remaining.return_value = [
        ("Food", date(2026, 12, 1), 500, 200, 300)
    ]

    app.show_budget_remaining()

    assert "$300.00" in capsys.readouterr().out


# Database Clearing Tests

@pytest.mark.parametrize("confirmation, expected", [
    ("yes", True),
    ("no", False)
])
def test_clear_transactions(app, confirmation, expected):
    with patch("builtins.input", return_value=confirmation):
        app.clear_transactions()

    assert app.transaction_repo.clear_all.called == expected


@pytest.mark.parametrize("confirmation, expected", [
    ("yes", True),
    ("no", False)
])
def test_clear_accounts(app, confirmation, expected):
    with patch("builtins.input", return_value=confirmation):
        app.clear_accounts()

    assert app.account_repo.clear_all.called == expected


@pytest.mark.parametrize("confirmation, expected", [
    ("yes", True),
    ("no", False)
])
def test_clear_everything(app, confirmation, expected):
    with patch("builtins.input", return_value=confirmation):
        app.clear_everything()

    assert app.clear_repo.clear_everything.called == expected


# Menu Navigation Tests

@pytest.mark.parametrize("choice, method", [
    ("1", "add_account"),
    ("2", "add_category"),
    ("3", "add_transaction"),
    ("4", "set_budget"),
    ("5", "view_accounts"),
    ("6", "view_transactions"),
    ("7", "show_spending_by_category"),
    ("8", "show_monthly_summary"),
    ("9", "show_budget_remaining"),
    ("10", "clear_transactions"),
    ("11", "clear_accounts"),
    ("12", "clear_everything")
])
def test_menu_options(app, choice, method):
    with patch.object(app, method) as mock_method:
        with patch("builtins.input", side_effect=[choice, "0"]):
            app.run()

        mock_method.assert_called_once()


def test_exit_application(app, capsys):
    with patch("builtins.input", return_value="0"):
        app.run()

    assert "Goodbye!" in capsys.readouterr().out


def test_invalid_menu_option(app, capsys):
    with patch("builtins.input", side_effect=["99", "0"]):
        app.run()

    assert "Invalid option" in capsys.readouterr().out