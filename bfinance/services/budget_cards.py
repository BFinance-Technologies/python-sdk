"""BudgetCards service for managing budget-linked cards."""

from typing import Any, Dict

from ..constants.endpoints import Endpoints
from .base import BaseService


class BudgetCardsService(BaseService):
    """Service for budget cards operations.

    Budget cards are linked to company budgets and have velocity-based
    spending controls instead of balance top-ups.
    """

    def issue(self, **kwargs: Any) -> Dict[str, Any]:
        """Issue a new budget card.

        Args:
            **kwargs: Card parameters (typeId, firstName, lastName, etc.)

        Returns:
            API response with issued card details

        Raises:
            HttpError: On API errors
            NetworkError: On network errors
        """
        return self._post(url=Endpoints.budget_cards.ISSUE, data=kwargs)

    def get_by_id(self, card_id: str) -> Dict[str, Any]:
        """Get budget card details.

        Args:
            card_id: Card ID

        Returns:
            API response with card details
        """
        return self._get(url=Endpoints.budget_cards.by_id(card_id))

    def freeze(self, card_id: str) -> Dict[str, Any]:
        """Freeze (temporarily block) a budget card."""
        return self._post(url=Endpoints.budget_cards.freeze(card_id))

    def unfreeze(self, card_id: str) -> Dict[str, Any]:
        """Unfreeze (unblock) a budget card."""
        return self._post(url=Endpoints.budget_cards.unfreeze(card_id))

    def delete(self, card_id: str) -> Dict[str, Any]:
        """Delete a budget card permanently."""
        return self._delete(url=Endpoints.budget_cards.delete(card_id))

    def set_pin(self, card_id: str, pin: str) -> Dict[str, Any]:
        """Set or change budget card PIN code."""
        return self._post(
            url=Endpoints.budget_cards.pin(card_id), data={"pin": pin}
        )

    def update_email(self, card_id: str, email: str) -> Dict[str, Any]:
        """Update email address associated with budget card."""
        return self._post(
            url=Endpoints.budget_cards.email(card_id), data={"email": email}
        )

    def update_phone_number(self, card_id: str, phone: str) -> Dict[str, Any]:
        """Update phone number associated with budget card."""
        return self._post(
            url=Endpoints.budget_cards.phone(card_id), data={"phone": phone}
        )

    def set_velocity_limits(self, card_id: str, **limits: Any) -> Dict[str, Any]:
        """Set velocity limits (spending rate controls) for budget card."""
        return self._post(
            url=Endpoints.budget_cards.velocity(card_id), data=limits
        )

    def get_sensitive(self, card_id: str) -> Dict[str, Any]:
        """Get sensitive card data (PAN, CVV, expiry).

        Warning:
            Never log this data! Contains full card number and CVV.
        """
        return self._get(url=Endpoints.budget_cards.sensitive(card_id))
