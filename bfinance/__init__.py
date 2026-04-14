"""BFinance SDK for Python.

Official Python SDK for BFinance Business API.

Quick Start:
    >>> from bfinance import BFinance
    >>>
    >>> client = BFinance(api_token="sk_test_...")
    >>> cards = client.prepaid_cards.get_list()

For more information, see https://docs.bfinance.app
"""

from .client import BFinance
from .config import BFinanceConfig, HttpLoggingConfig
from .http.errors import BFinanceError, HttpError, NetworkError

__version__ = "0.2.0"

__all__ = [
    "BFinance",
    "BFinanceConfig",
    "HttpLoggingConfig",
    "BFinanceError",
    "HttpError",
    "NetworkError",
]