"""PhysicalCards service for ordering and activating physical cards."""

from typing import Any, Dict, Optional

from ..constants.endpoints import Endpoints
from .base import BaseService


class PhysicalCardsService(BaseService):
    """Service for physical cards operations.

    Physical cards are physical versions of virtual cards that can be
    ordered and delivered to cardholders.
    """

    def order(
        self,
        card_id: str,
        card_type: str,
        shipping_data: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Order a physical card for an existing virtual card.

        Args:
            card_id: Virtual card ID to order physical version for
            card_type: ``"budget"`` or ``"prepaid"``
            shipping_data: Dict with keys ``firstName``, ``lastName``, ``email``,
                ``phone``, ``phoneCode``, ``addressLine1``, ``addressLine2``
                (optional), ``city``, ``state``, ``postalCode``, ``country``.

        Returns:
            API response confirming order

        Raises:
            HttpError: On API errors
            NetworkError: On network errors
        """
        payload: Dict[str, Any] = {
            "cardType": card_type,
            "shippingData": shipping_data,
        }
        return self._post(url=Endpoints.physical_cards.order(card_id), data=payload)

    def activate(
        self,
        card_id: str,
        card_type: str,
        code: str,
    ) -> Dict[str, Any]:
        """Activate a physical card after receiving it.

        Args:
            card_id: Physical card ID to activate
            card_type: ``"budget"`` or ``"prepaid"``
            code: Activation code printed on the card carrier

        Returns:
            API response confirming activation

        Raises:
            HttpError: On API errors
            NetworkError: On network errors
        """
        payload: Dict[str, Any] = {"cardType": card_type, "code": code}
        return self._post(
            url=Endpoints.physical_cards.activate(card_id), data=payload
        )
