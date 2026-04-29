from __future__ import annotations
from typing import Iterable, Mapping, Any
from .datasets import normalize_balance_series, normalize_gas_series

NEAR_PURPLE = "#7C3AED"
NEAR_GREEN = "#00C08B"

def _plt():
    try:
        import matplotlib.pyplot as plt
    except Exception as exc:
        raise RuntimeError("install near-matplotlib-ext[plot] to use plotting helpers") from exc
    return plt

def style_near_axes(ax, title: str | None = None):
    ax.grid(True, alpha=0.2)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if title:
        ax.set_title(title)
    return ax

def plot_gas_usage(rows: Iterable[Mapping[str, Any]], ax=None, title: str = "NEAR gas usage"):
    data = normalize_gas_series(rows)
    plt = _plt()
    ax = ax or plt.subplots(figsize=(8, 4))[1]
    ax.bar([r["label"] for r in data], [r["tgas"] for r in data], color=NEAR_PURPLE)
    ax.set_ylabel("TGas")
    return style_near_axes(ax, title)

def plot_account_balances(rows: Iterable[Mapping[str, Any]], ax=None, title: str = "NEAR account balances"):
    data = normalize_balance_series(rows)
    plt = _plt()
    ax = ax or plt.subplots(figsize=(8, 4))[1]
    ax.plot([r["account_id"] for r in data], [r["near"] for r in data], marker="o", color=NEAR_GREEN)
    ax.set_ylabel("NEAR")
    return style_near_axes(ax, title)
