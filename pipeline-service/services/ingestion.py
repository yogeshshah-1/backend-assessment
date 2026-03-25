import os
from datetime import date, datetime
from decimal import Decimal

import httpx
from sqlalchemy.orm import Session
from sqlalchemy.dialects.postgresql import insert

from models.customer import Customer

MOCK_SERVER_URL = os.getenv("MOCK_SERVER_URL", "http://localhost:5000")


def fetch_all_customers_from_flask() -> list[dict]:
    """Fetch all customers from Flask mock server handling pagination."""
    all_customers = []
    page = 1
    limit = 10

    while True:
        response = httpx.get(
            f"{MOCK_SERVER_URL}/api/customers",
            params={"page": page, "limit": limit},
            timeout=30.0
        )
        response.raise_for_status()
        data = response.json()

        customers = data.get("data", [])
        if not customers:
            break

        all_customers.extend(customers)

        total = data.get("total", 0)
        if page * limit >= total:
            break

        page += 1

    return all_customers


def upsert_customers(db: Session, customers: list[dict]) -> int:
    """Upsert customers into PostgreSQL. Returns count of processed records."""
    if not customers:
        return 0

    for customer in customers:
        stmt = insert(Customer).values(
            customer_id=customer["customer_id"],
            first_name=customer["first_name"],
            last_name=customer["last_name"],
            email=customer["email"],
            phone=customer.get("phone"),
            address=customer.get("address"),
            date_of_birth=date.fromisoformat(customer["date_of_birth"]) if customer.get("date_of_birth") else None,
            account_balance=Decimal(str(customer["account_balance"])) if customer.get("account_balance") is not None else None,
            created_at=datetime.fromisoformat(customer["created_at"]) if customer.get("created_at") else None,
        ).on_conflict_do_update(
            index_elements=["customer_id"],
            set_={
                "first_name": customer["first_name"],
                "last_name": customer["last_name"],
                "email": customer["email"],
                "phone": customer.get("phone"),
                "address": customer.get("address"),
                "date_of_birth": date.fromisoformat(customer["date_of_birth"]) if customer.get("date_of_birth") else None,
                "account_balance": Decimal(str(customer["account_balance"])) if customer.get("account_balance") is not None else None,
                "created_at": datetime.fromisoformat(customer["created_at"]) if customer.get("created_at") else None,
            }
        )
        db.execute(stmt)

    db.commit()
    return len(customers)
