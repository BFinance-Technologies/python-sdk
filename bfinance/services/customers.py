"""Customers service for managing customer accounts and KYC."""

from typing import Any, Dict

from ..constants.endpoints import Endpoints
from .base import BaseService


class CustomersService(BaseService):
    """Service for customer (account holder) operations.

    Handles customer creation, KYC verification via Sumsub,
    and feature access requests.
    """

    def create_individual(self, **customer_data: Any) -> Dict[str, Any]:
        """Create a new individual customer account.

        Args:
            **customer_data: Customer information (type, firstName, lastName,
                           email, birthDate, nationality, nationalId, address, phone)

        Returns:
            API response with created customer

        Raises:
            HttpError: On API errors (e.g., validation errors)
            NetworkError: On network errors
        """
        return self._post(url=Endpoints.customers.ENTRY, data=customer_data)

    def create_via_sumsub(self, **sumsub_data: Any) -> Dict[str, Any]:
        """Create customer via Sumsub KYC platform.

        Args:
            **sumsub_data: Sumsub-specific parameters

        Returns:
            API response with Sumsub verification URL
        """
        return self._post(url=Endpoints.customers.SUMSUB, data=sumsub_data)

    def get_by_id(self, customer_id: str) -> Dict[str, Any]:
        """Get customer details by ID.

        Args:
            customer_id: Customer ID

        Returns:
            API response with customer details including KYC status
        """
        return self._get(url=Endpoints.customers.by_id(customer_id))

    def request_feature_access(
        self, customer_id: str, feature_type: str, **params: Any
    ) -> Dict[str, Any]:
        """Request access to features (cards, virtual accounts, etc).

        Args:
            customer_id: Customer ID
            feature_type: Feature type (e.g., "cards", "virtual-account")
            **params: Additional parameters (e.g., cardType)

        Returns:
            API response confirming request
        """
        data = {"type": feature_type, **params}
        return self._post(
            url=Endpoints.customers.request_access(customer_id), data=data
        )
