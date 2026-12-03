import pytest

from db import Database


@pytest.fixture(autouse=True)
def test_database(monkeypatch):
    monkeypatch.setenv("DB_NAME", "finance_tracker_test")

    db = Database()

    assert db.dbname == "finance_tracker_test"

    def reset_database():
        conn = db.get_connection()

        try:
            with conn, conn.cursor() as cur:
                cur.execute("SELECT current_database();")

                assert cur.fetchone()[0] == "finance_tracker_test"

                cur.execute("""
                        TRUNCATE TABLE
                            transactions,
                            budgets,
                            categories,
                            accounts,
                            import_batches
                        RESTART IDENTITY CASCADE;
                    """)
        finally:
            conn.close()

    reset_database()

    yield db

    reset_database()