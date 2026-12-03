from db import Database


class AccountRepository:
    def __init__(self):
        self.db = Database()

    def create(self, account):
        sql = """
        INSERT INTO accounts (account_name, account_type, balance)
        VALUES (%s,%s,%s)
        ON CONFLICT (account_name) DO NOTHING
        RETURNING account_id;
        """

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql, (
                account.account_name,
                account.account_type,
                account.balance
            ))

            result = cur.fetchone()

            if result:
                return result[0]

            cur.execute(
                "SELECT account_id FROM accounts WHERE account_name=%s",
                (account.account_name,)
            )

            return cur.fetchone()[0]

    def get_all(self):
        sql = """
        SELECT account_id, account_name, account_type, balance
        FROM accounts
        ORDER BY account_id;
        """

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()

    def clear_all(self):
        sql = "DELETE FROM accounts;"

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            conn.commit()


class CategoryRepository:
    def __init__(self):
        self.db = Database()

    def create(self, category):
        sql = """
        INSERT INTO categories (category_name, description)
        VALUES (%s,%s)
        ON CONFLICT (category_name) DO NOTHING
        RETURNING category_id;
        """

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql, (
                category.category_name,
                category.description
            ))

            result = cur.fetchone()

            if result:
                return result[0]

            cur.execute(
                "SELECT category_id FROM categories WHERE category_name=%s",
                (category.category_name,)
            )

            return cur.fetchone()[0]

    def get_all(self):
        sql = """
        SELECT category_id, category_name, description
        FROM categories
        ORDER BY category_id;
        """

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()

    def clear_all(self):
        sql = "DELETE FROM categories;"

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            conn.commit()


class BudgetRepository:
    def __init__(self):
        self.db = Database()

    def create(self, budget):
        sql = """
        INSERT INTO budgets (category_id, budget_month, monthly_limit)
        VALUES (%s,%s,%s)
        ON CONFLICT (category_id, budget_month)
        DO UPDATE SET monthly_limit = EXCLUDED.monthly_limit
        RETURNING budget_id;
        """

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql, (
                budget.category_id,
                budget.budget_month,
                budget.monthly_limit
            ))

            return cur.fetchone()[0]

    def get_all(self):
        sql = """
        SELECT b.budget_id, c.category_name, b.budget_month, b.monthly_limit
        FROM budgets b
        JOIN categories c ON b.category_id = c.category_id
        ORDER BY b.budget_month, c.category_name;
        """

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()

    def clear_all(self):
        sql = "DELETE FROM budgets;"

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            conn.commit()


class TransactionRepository:
    def __init__(self):
        self.db = Database()

    def create(self, transaction):
        sql = """
        INSERT INTO transactions
        (account_id, category_id, import_batch_id, amount,
         transaction_type, description, transaction_date)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        RETURNING transaction_id;
        """

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql, (
                transaction.account_id,
                transaction.category_id,
                transaction.import_batch_id,
                transaction.amount,
                transaction.transaction_type,
                transaction.description,
                transaction.transaction_date
            ))

            return cur.fetchone()[0]

    def get_all(self):
        sql = """
        SELECT t.transaction_id,
               a.account_name,
               c.category_name,
               t.amount,
               t.transaction_type,
               t.description,
               t.transaction_date
        FROM transactions t
        JOIN accounts a ON t.account_id = a.account_id
        JOIN categories c ON t.category_id = c.category_id
        ORDER BY t.transaction_date DESC, t.transaction_id DESC;
        """

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()

    def clear_all(self):
        sql = "DELETE FROM transactions;"

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            conn.commit()


class DatabaseClearRepository:
    def __init__(self):
        self.db = Database()

    def clear_everything(self):
        sql = """
        DELETE FROM transactions;
        DELETE FROM budgets;
        DELETE FROM categories;
        DELETE FROM accounts;
        DELETE FROM import_batches;
        """

        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            conn.commit()