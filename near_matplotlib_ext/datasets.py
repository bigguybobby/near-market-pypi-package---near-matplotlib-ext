from __future__ import annotations
from decimal import Decimal
from typing import Iterable, Mapping, Any

YOCTO = Decimal("1000000000000000000000000")

def normalize_gas_series(rows: Iterable[Mapping[str, Any]]) -> list[dict[str, float | str]]:
    normalized = []
    for idx, row in enumerate(rows):
        gas = Decimal(str(row.get("gas_burnt") or row.get("gas") or 0)) / Decimal("1000000000000")
        normalized.append({"label": str(row.get("label") or row.get("method") or idx), "tgas": float(gas)})
    return normalized

def normalize_balance_series(rows: Iterable[Mapping[str, Any]]) -> list[dict[str, float | str]]:
    normalized = []
    for row in rows:
        amount = Decimal(str(row.get("amount") or row.get("balance") or 0)) / YOCTO
        normalized.append({"account_id": str(row.get("account_id") or row.get("account") or "unknown"), "near": float(amount)})
    return normalized
