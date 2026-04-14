"""Finance service for crypto deposit addresses."""

from typing import Any, Dict

from ..constants.endpoints import Endpoints
from .base import BaseService


class FinanceService(BaseService):
    """Service for finance operations.

    Supported networks: ``ethereum``, ``tron``, ``solana``, ``polygon``, ``ton``, ``bnb``.
    Supported currencies: ``usdc``, ``usdt``.
    """

    def get_crypto_deposit_address(
        self, network: str, currency: str
    ) -> Dict[str, Any]:
        """Generate (or return existing) crypto deposit address.

        Args:
            network: Blockchain network (e.g. ``"ethereum"``)
            currency: Stablecoin currency (``"usdc"`` or ``"usdt"``)

        Returns:
            API response with ``address``, ``network``, ``currency``.
        """
        return self._get(
            url=Endpoints.finance.DEPOSIT,
            params={"network": network, "currency": currency},
        )
