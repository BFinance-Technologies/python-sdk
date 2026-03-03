"""Utils service for utility functions (validation, lookups, etc)."""

from typing import Any, Dict, Optional

from ..constants.endpoints import Endpoints
from .base import BaseService


class UtilsService(BaseService):
    """Service for utility operations.

    Provides helper functions for validation and lookups
    (IBAN validation, bank lookup, MCC codes, etc).
    """

    def get_mcc_description(self, mcc: Optional[str] = None) -> Dict[str, Any]:
        """Get MCC (Merchant Category Code) descriptions.

        Args:
            mcc: Optional specific MCC code. If not provided, returns all codes.

        Returns:
            API response with MCC code descriptions

        Example:
            >>> # Get all MCC codes
            >>> response = service.get_mcc_description()
            >>>
            >>> # Get specific code
            >>> response = service.get_mcc_description("5411")  # Grocery stores
        """
        data = {"mcc": mcc} if mcc else {}
        return self._post(url=Endpoints.utils.MCC, data=data)

    def validate_iban(self, iban: str) -> Dict[str, Any]:
        """Validate an IBAN number.

        Args:
            iban: IBAN to validate

        Returns:
            API response with validation result (valid: true/false)

        Example:
            >>> response = service.validate_iban("GB82WEST12345698765432")
            >>> if response["data"]["valid"]:
            ...     print("IBAN is valid")
        """
        return self._post(url=Endpoints.utils.VALIDATE_IBAN, data={"iban": iban})

    def get_bank_by_swift(self, swift: str) -> Dict[str, Any]:
        """Get bank information by SWIFT/BIC code.

        Args:
            swift: SWIFT/BIC code

        Returns:
            API response with bank details (name, address, country, etc.)

        Example:
            >>> response = service.get_bank_by_swift("CHASUS33")
            >>> bank_name = response["data"]["bankName"]
        """
        return self._post(url=Endpoints.utils.BANK_BY_SWIFT, data={"swift": swift})
