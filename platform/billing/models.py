"""Billing domain models."""

from dataclasses import dataclass


@dataclass
class Invoice:
    invoice_id: str
    account_id: str
    amount_cents: int
    currency: str = "USD"
