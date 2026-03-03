"""VirtualAccounts service for creating virtual bank accounts."""

from typing import Any, Dict

from ..constants.endpoints import Endpoints
from .base import BaseService


class VirtualAccountsService(BaseService):
    """Service for virtual accounts operations.

    Virtual accounts allow customers to receive payments via bank transfers
    (IBAN, SWIFT, etc.) which are automatically credited to their balance.
    """

    def get_list(self, customer_id: str) -> Dict[str, Any]:
        """Get list of virtual accounts for a customer.

        Args:
            customer_id: Customer ID

        Returns:
            API response with virtual accounts list
        """
        return self._get(url=Endpoints.virtual_accounts.list(customer_id))

    def get_eligibility(self, customer_id: str) -> Dict[str, Any]:
        """Check if customer is eligible for virtual account.

        Args:
            customer_id: Customer ID

        Returns:
            API response with eligibility status
        """
        return self._get(url=Endpoints.virtual_accounts.eligibility(customer_id))

    def create(self, customer_id: str, **account_data: Any) -> Dict[str, Any]:
        """Create a virtual account for customer.

        Args:
            customer_id: Customer ID
            **account_data: Account parameters (currency, type, etc.)

        Returns:
            API response with created virtual account (IBAN, SWIFT, etc.)
        """
        return self._post(
            url=Endpoints.virtual_accounts.create(customer_id), data=account_data
        )
