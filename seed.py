from datetime import datetime

import pandas as pd

from db import Database

CSV_FILE = "personal_finance_tracker_dataset.csv"


def seed_database():
    db = Database()
    df = pd.read_csv(CSV_FILE)

    print("Seeding database...")

    with db.get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                INSERT INTO accounts (account_name, account_type, balance)
                VALUES (%s, %s, %s)
                ON CONFLICT (account_name) DO UPDATE
                SET account_name = EXCLUDED.account_name
                RETURNING account_id;
            """, ("Imported Account", "Checking", 0.00))

            account_id = cur.fetchone()[0]

            cur.execute("""
                INSERT INTO import_batches (source_name, row_count)
                VALUES (%s, %s)
                RETURNING import_batch_id;
            """, (CSV_FILE, len(df)))

            import_batch_id = cur.fetchone()[0]

            category_cache = {}

            for _, row in df.iterrows():
                category_name = str(row["category"])

                if category_name not in category_cache:
                    cur.execute("""
                        INSERT INTO categories (category_name, description)
                        VALUES (%s, %s)
                        ON CONFLICT (category_name) DO UPDATE
                        SET category_name = EXCLUDED.category_name
                        RETURNING category_id;
                    """, (category_name, "Imported from Kaggle"))

                    category_cache[category_name] = cur.fetchone()[0]

                category_id = category_cache[category_name]

                transaction_date = datetime.strptime(
                    str(row["date"]),
                    "%Y-%m-%d"
                ).date()

                monthly_income = float(row["monthly_income"])
                monthly_expense = float(row["monthly_expense_total"])

                income_type = str(row["income_type"])

                if monthly_income > 0:
                    cur.execute("""
                        INSERT INTO transactions
                        (account_id, category_id, import_batch_id, amount,
                         transaction_type, description, transaction_date)
                        VALUES (%s, %s, %s, %s, %s, %s, %s);
                    """, (
                        account_id,
                        category_id,
                        import_batch_id,
                        monthly_income,
                        "income",
                        income_type + " income",
                        transaction_date
                    ))

                if monthly_expense > 0:
                    cur.execute("""
                        INSERT INTO transactions
                        (account_id, category_id, import_batch_id, amount,
                         transaction_type, description, transaction_date)
                        VALUES (%s, %s, %s, %s, %s, %s, %s);
                    """, (
                        account_id,
                        category_id,
                        import_batch_id,
                        monthly_expense,
                        "expense",
                        "Monthly expenses",
                        transaction_date
                    ))

        conn.commit()

    print("Database seeding complete.")


if __name__ == "__main__":
    seed_database()