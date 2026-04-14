"""Balance service for reading user balance."""

from typing import Any, Dict

from ..constants.endpoints import Endpoints
from .base import BaseService


class BalanceService(BaseService):
    """Service for balance operations."""

    def get_user_balance(self) -> Dict[str, Any]:
        """Get the current user's balance in EUR and USD.

        Returns:
            API response with ``eur`` and ``usd`` fields.

        Raises:
            HttpError: On API errors
            NetworkError: On network errors
        """
        return self._get(url=Endpoints.balance.GET)
