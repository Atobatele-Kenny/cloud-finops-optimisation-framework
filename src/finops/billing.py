"""Normalised billing records; amounts use decimal currency arithmetic."""
import csv
from decimal import Decimal
from datetime import date
from collections import defaultdict

def load_billing(path):
    totals = defaultdict(Decimal)
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            day = date.fromisoformat(row["date"])
            provider = row["provider"].strip().lower()
            currency = row["currency"].strip().upper()
            amount = Decimal(row["cost"])
            if provider not in {"aws", "azure"} or not amount.is_finite() or len(currency) != 3:
                raise ValueError("Invalid billing record")
            totals[(day.isoformat()[:7], provider, currency)] += amount
    return dict(totals)
