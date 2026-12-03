from unittest.mock import patch

from db import Database


def test_database_configuration(monkeypatch):
    monkeypatch.setenv("DB_HOST", "localhost")
    monkeypatch.setenv("DB_PORT", "5432")
    monkeypatch.setenv("DB_NAME", "finance_tracker_test")
    monkeypatch.setenv("DB_USER", "test_user")
    monkeypatch.setenv("DB_PASSWORD", "test_password")

    db = Database()

    assert db.host == "localhost"
    assert db.port == "5432"
    assert db.dbname == "finance_tracker_test"
    assert db.user == "test_user"
    assert db.password == "test_password"

@patch("db.psycopg2.connect")
def test_get_connection(mock_connect, monkeypatch):
    monkeypatch.setenv("DB_HOST", "localhost")
    monkeypatch.setenv("DB_PORT", "5432")
    monkeypatch.setenv("DB_NAME", "finance_tracker_test")
    monkeypatch.setenv("DB_USER", "test_user")
    monkeypatch.setenv("DB_PASSWORD", "test_password")

    db = Database()
    connection = db.get_connection()

    mock_connect.assert_called_once_with(
        host="localhost",
        port="5432",
        dbname="finance_tracker_test",
        user="test_user",
        password="test_password"
    )

    assert connection == mock_connect.return_value