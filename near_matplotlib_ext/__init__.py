'''Matplotlib extensions for NEAR analytics.'''
from .datasets import normalize_gas_series, normalize_balance_series
from .plots import plot_gas_usage, plot_account_balances, style_near_axes
__all__ = ["normalize_gas_series", "normalize_balance_series", "plot_gas_usage", "plot_account_balances", "style_near_axes"]
__version__ = "0.1.0"
