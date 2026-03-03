"""PhysicalCards service for ordering and activating physical cards."""

from typing import Any, Dict

from ..constants.endpoints import Endpoints
from .base import BaseService


class PhysicalCardsService(BaseService):
    """Service for physical cards operations.

    Physical cards are physical versions of virtual cards that can be
    ordered and delivered to cardholders.
    """

    def order(self, card_id: str) -> Dict[str, Any]:
        """Order a physical card for an existing virtual card.

        Args:
            card_id: Virtual card ID to order physical version for

        Returns:
            API response confirming order

        Raises:
            HttpError: On API errors
            NetworkError: On network errors
        """
        return self._post(url=Endpoints.physical_cards.order(card_id))

    def activate(self, card_id: str) -> Dict[str, Any]:
        """Activate a physical card after receiving it.

        Args:
            card_id: Physical card ID to activate

        Returns:
            API response confirming activation

        Raises:
            HttpError: On API errors
            NetworkError: On network errors
        """
        return self._post(url=Endpoints.physical_cards.activate(card_id))
