from datetime import date
from unittest.mock import MagicMock, patch

import pytest

from report_service import ReportService


@pytest.fixture
def mock_db():
    with patch("report_service.Database") as mock_database:
        connection = MagicMock()
        cursor = MagicMock()

        mock_database.return_value.get_connection.return_value = connection

        connection.__enter__.return_value = connection
        connection.cursor.return_value.__enter__.return_value = cursor

        yield cursor

def test_spending_by_category(mock_db):
    expected = [
        ("Food", 250),
        ("Gas", 100)
    ]

    mock_db.fetchall.return_value = expected

    service = ReportService()

    assert service.spending_by_category() == expected
    mock_db.execute.assert_called_once()

def test_monthly_summary(mock_db):
    expected = [
        (date(2026, 12, 1), 3000, 1000, 2000)
    ]

    mock_db.fetchall.return_value = expected

    service = ReportService()

    assert service.monthly_summary() == expected
    mock_db.execute.assert_called_once()

def test_budget_remaining(mock_db):
    expected = [
        ("Food", date(2026, 12, 1), 500, 200, 300)
    ]

    mock_db.fetchall.return_value = expected

    service = ReportService()

    assert service.budget_remaining() == expected
    mock_db.execute.assert_called_once()

def test_empty_spending_report(mock_db):
    mock_db.fetchall.return_value = []

    service = ReportService()

    assert service.spending_by_category() == []

def test_empty_monthly_summary(mock_db):
    mock_db.fetchall.return_value = []

    service = ReportService()

    assert service.monthly_summary() == []

def test_empty_budget_report(mock_db):
    mock_db.fetchall.return_value = []

    service = ReportService()

    assert service.budget_remaining() == []