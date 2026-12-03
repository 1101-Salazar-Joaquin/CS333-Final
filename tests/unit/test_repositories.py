from datetime import date
from unittest.mock import MagicMock, patch

import pytest

from models import Account, Budget, Category, Transaction
from repositories import (
    AccountRepository,
    BudgetRepository,
    CategoryRepository,
    DatabaseClearRepository,
    TransactionRepository,
)


@pytest.fixture
def mock_db():
    with patch("repositories.Database") as mock_database:
        connection = MagicMock()
        cursor = MagicMock()

        mock_database.return_value.get_connection.return_value = connection

        connection.__enter__.return_value = connection
        connection.cursor.return_value.__enter__.return_value = cursor

        yield connection, cursor


# Account Repository Tests

def test_create_account(mock_db):
    _connection, cursor = mock_db
    cursor.fetchone.return_value = (1,)

    repo = AccountRepository()
    account = Account("Checking", "Checking", 12000)

    assert repo.create(account) == 1
    cursor.execute.assert_called_once()


def test_create_existing_account(mock_db):
    _connection, cursor = mock_db
    cursor.fetchone.side_effect = [None, (1,)]

    repo = AccountRepository()
    account = Account("Checking", "Checking", 12000)

    assert repo.create(account) == 1
    assert cursor.execute.call_count == 2


def test_get_all_accounts(mock_db):
    _connection, cursor = mock_db
    cursor.fetchall.return_value = [
        (1, "Checking", "Checking", 12000)
    ]

    repo = AccountRepository()

    assert repo.get_all() == [
        (1, "Checking", "Checking", 12000)
    ]


def test_clear_accounts(mock_db):
    connection, cursor = mock_db

    repo = AccountRepository()
    repo.clear_all()

    cursor.execute.assert_called_once_with(
        "DELETE FROM accounts;"
    )
    connection.commit.assert_called_once()


# Category Repository Tests

def test_create_category(mock_db):
    _connection, cursor = mock_db
    cursor.fetchone.return_value = (1,)

    repo = CategoryRepository()
    category = Category("Food", "Groceries")

    assert repo.create(category) == 1
    cursor.execute.assert_called_once()


def test_create_existing_category(mock_db):
    _connection, cursor = mock_db
    cursor.fetchone.side_effect = [None, (1,)]

    repo = CategoryRepository()
    category = Category("Food", "Groceries")

    assert repo.create(category) == 1
    assert cursor.execute.call_count == 2


def test_get_all_categories(mock_db):
    _connection, cursor = mock_db
    cursor.fetchall.return_value = [
        (1, "Food", "Groceries")
    ]

    repo = CategoryRepository()

    assert repo.get_all() == [
        (1, "Food", "Groceries")
    ]


def test_clear_categories(mock_db):
    connection, cursor = mock_db

    repo = CategoryRepository()
    repo.clear_all()

    cursor.execute.assert_called_once_with(
        "DELETE FROM categories;"
    )
    connection.commit.assert_called_once()

# Budget Repository Tests

def test_create_budget(mock_db):
    _connection, cursor = mock_db
    cursor.fetchone.return_value = (1,)

    repo = BudgetRepository()
    budget = Budget(1, date(2026, 12, 1), 500)

    assert repo.create(budget) == 1
    cursor.execute.assert_called_once()

def test_get_all_budgets(mock_db):
    _connection, cursor = mock_db
    cursor.fetchall.return_value = [
        (1, "Food", date(2026, 12, 1), 500)
    ]

    repo = BudgetRepository()

    assert repo.get_all() == [
        (1, "Food", date(2026, 12, 1), 500)
    ]


def test_clear_budgets(mock_db):
    connection, cursor = mock_db

    repo = BudgetRepository()
    repo.clear_all()

    cursor.execute.assert_called_once_with(
        "DELETE FROM budgets;"
    )
    connection.commit.assert_called_once()


# Transaction Repository Tests

def test_create_transaction(mock_db):
    _connection, cursor = mock_db
    cursor.fetchone.return_value = (1,)

    repo = TransactionRepository()

    transaction = Transaction(
        account_id=1,
        category_id=1,
        amount=100,
        transaction_type="expense",
        description="Groceries",
        transaction_date=date(2026, 12, 2)
    )

    assert repo.create(transaction) == 1

    cursor.execute.assert_called_once()

    assert cursor.execute.call_args.args[1] == (
        1, 1, None, 100, "expense",
        "Groceries", date(2026, 12, 2)
    )


def test_get_all_transactions(mock_db):
    _connection, cursor = mock_db

    expected = [
        (
            1, "Checking", "Food", 100,
            "expense", "Groceries",
            date(2026, 12, 2)
        )
    ]

    cursor.fetchall.return_value = expected

    repo = TransactionRepository()

    assert repo.get_all() == expected


def test_clear_transactions(mock_db):
    connection, cursor = mock_db

    repo = TransactionRepository()
    repo.clear_all()

    cursor.execute.assert_called_once_with(
        "DELETE FROM transactions;"
    )
    connection.commit.assert_called_once()


# Database Clear Repository Tests

def test_clear_entire_database(mock_db):
    connection, cursor = mock_db

    repo = DatabaseClearRepository()
    repo.clear_everything()

    cursor.execute.assert_called_once()
    connection.commit.assert_called_once()

    sql = cursor.execute.call_args.args[0]

    assert "DELETE FROM transactions" in sql
    assert "DELETE FROM budgets" in sql
    assert "DELETE FROM categories" in sql
    assert "DELETE FROM accounts" in sql
    assert "DELETE FROM import_batches" in sql