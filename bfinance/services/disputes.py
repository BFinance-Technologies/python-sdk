"""Disputes service for managing transaction disputes and chargebacks."""

from typing import Any, Dict

from ..constants.endpoints import Endpoints
from .base import BaseService


class DisputesService(BaseService):
    """Service for disputes operations.

    Handles creation and management of transaction disputes (chargebacks).
    """

    def create(self, **dispute_data: Any) -> Dict[str, Any]:
        """Create a new dispute for a transaction.

        Args:
            **dispute_data: Dispute information (transactionId, reason, etc.)

        Returns:
            API response with created dispute

        Raises:
            HttpError: On API errors
            NetworkError: On network errors
        """
        return self._post(url=Endpoints.disputes.CREATE, data=dispute_data)

    def get_status(self, dispute_id: str) -> Dict[str, Any]:
        """Get current status of a dispute.

        Args:
            dispute_id: Dispute ID

        Returns:
            API response with dispute status
        """
        return self._get(url=Endpoints.disputes.status(dispute_id))

    def cancel(self, dispute_id: str) -> Dict[str, Any]:
        """Cancel an ongoing dispute.

        Args:
            dispute_id: Dispute ID

        Returns:
            API response confirming cancellation
        """
        return self._post(url=Endpoints.disputes.cancel(dispute_id))
