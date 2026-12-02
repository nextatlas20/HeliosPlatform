"""Billing API surface."""


def quote(account_id: str, period: str) -> dict:
    return {"account_id": account_id, "period": period, "currency": "USD"}


def charge(invoice_id: str, amount_cents: int) -> bool:
    return amount_cents > 0 and bool(invoice_id)
