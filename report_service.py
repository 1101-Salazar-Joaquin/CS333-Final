from db import Database


class ReportService:
    def __init__(self):
        self.db = Database()

    def spending_by_category(self):
        sql = """
        SELECT c.category_name, COALESCE(SUM(t.amount), 0) AS total_spent
        FROM categories c
        LEFT JOIN transactions t
            ON c.category_id = t.category_id
            AND t.transaction_type = 'expense'
        GROUP BY c.category_name
        ORDER BY total_spent DESC;
        """
        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()

    def monthly_summary(self):
        sql = """
        SELECT DATE_TRUNC('month', transaction_date)::date AS month,
               SUM(CASE WHEN transaction_type = 'income' THEN amount ELSE 0 END) AS total_income,
               SUM(CASE WHEN transaction_type = 'expense' THEN amount ELSE 0 END) AS total_expenses,
               SUM(CASE WHEN transaction_type = 'income' THEN amount ELSE -amount END) AS net_total
        FROM transactions
        GROUP BY DATE_TRUNC('month', transaction_date)
        ORDER BY month;
        """
        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()

    def budget_remaining(self):
        sql = """
        SELECT c.category_name,
               b.budget_month,
               b.monthly_limit,
               COALESCE(SUM(t.amount), 0) AS spent,
               b.monthly_limit - COALESCE(SUM(t.amount), 0) AS remaining
        FROM budgets b
        JOIN categories c ON b.category_id = c.category_id
        LEFT JOIN transactions t
            ON t.category_id = b.category_id
            AND t.transaction_type = 'expense'
            AND DATE_TRUNC('month', t.transaction_date)::date = b.budget_month
        GROUP BY c.category_name, b.budget_month, b.monthly_limit
        ORDER BY b.budget_month, c.category_name;
        """
        with self.db.get_connection() as conn, conn.cursor() as cur:
            cur.execute(sql)
            return cur.fetchall()