from dataclasses import dataclass
from datetime import date


@dataclass
class Account:
    account_name: str
    account_type: str
    balance: float = 0.0
    account_id: int | None = None

@dataclass
class Category:
    category_name: str
    description: str = ""
    category_id: int | None = None

@dataclass
class Budget:
    category_id: int
    budget_month: date
    monthly_limit: float
    budget_id: int | None = None

@dataclass
class Transaction:
    account_id: int
    category_id: int
    amount: float
    transaction_type: str
    description: str
    transaction_date: date
    import_batch_id: int | None = None
    transaction_id: int | None = None
