from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from seed import seed_database


@pytest.fixture
def mock_seed():
    with patch("seed.Database") as mock_database, \
         patch("seed.pd.read_csv") as mock_csv:

        connection = MagicMock()
        cursor = MagicMock()

        mock_database.return_value.get_connection.return_value = connection
        connection.__enter__.return_value = connection
        connection.cursor.return_value.__enter__.return_value = cursor

        yield connection, cursor, mock_csv


def test_seed_income_and_expense(mock_seed):
    connection, cursor, mock_csv = mock_seed

    mock_csv.return_value = pd.DataFrame([
        {
            "category": "Food",
            "date": "2026-12-01",
            "monthly_income": 3000,
            "monthly_expense_total": 500,
            "income_type": "Salary"
        }
    ])

    cursor.fetchone.side_effect = [
        (1,), (1,), (1,)
    ]

    seed_database()

    assert cursor.execute.call_count == 5
    connection.commit.assert_called_once()


def test_seed_zero_income_and_expense(mock_seed):
    connection, cursor, mock_csv = mock_seed

    mock_csv.return_value = pd.DataFrame([
        {
            "category": "Food",
            "date": "2026-12-01",
            "monthly_income": 0,
            "monthly_expense_total": 0,
            "income_type": "Salary"
        }
    ])

    cursor.fetchone.side_effect = [
        (1,), (1,), (1,)
    ]

    seed_database()

    assert cursor.execute.call_count == 3
    connection.commit.assert_called_once()


def test_seed_duplicate_category(mock_seed):
    connection, cursor, mock_csv = mock_seed

    mock_csv.return_value = pd.DataFrame([
        {
            "category": "Food",
            "date": "2026-12-01",
            "monthly_income": 1000,
            "monthly_expense_total": 100,
            "income_type": "Salary"
        },
        {
            "category": "Food",
            "date": "2026-12-02",
            "monthly_income": 500,
            "monthly_expense_total": 50,
            "income_type": "Salary"
        }
    ])

    cursor.fetchone.side_effect = [
        (1,), (1,), (1,)
    ]

    seed_database()

    assert cursor.execute.call_count == 7
    assert cursor.fetchone.call_count == 3
    connection.commit.assert_called_once()


def test_seed_empty_csv(mock_seed):
    connection, cursor, mock_csv = mock_seed

    mock_csv.return_value = pd.DataFrame()

    cursor.fetchone.side_effect = [
        (1,), (1,)
    ]

    seed_database()

    assert cursor.execute.call_count == 2
    connection.commit.assert_called_once()


def test_seed_missing_csv(mock_seed):
    connection, cursor, mock_csv = mock_seed

    mock_csv.side_effect = FileNotFoundError

    with pytest.raises(FileNotFoundError):
        seed_database()

    cursor.execute.assert_not_called()
    connection.commit.assert_not_called()