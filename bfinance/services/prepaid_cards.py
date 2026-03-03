"""PrepaidCards service for managing prepaid cards.

This service provides methods for:
- Issuing and reissuing cards
- Managing card lifecycle (freeze/unfreeze/delete)
- Financial operations (top-up, withdraw)
- Transaction management
- Card settings (PIN, email, phone, limits)
"""

from typing import Any, Dict, Optional

from ..constants.endpoints import Endpoints
from ..models.common import PaginationParams
from .base import BaseService


class PrepaidCardsService(BaseService):
    """Service for prepaid cards operations.

    This service handles all operations related to prepaid cards including
    card issuance, lifecycle management, financial operations, and settings.

    All methods use the underlying HttpClient for API communication and
    will raise HttpError or NetworkError on failures.
    """

    # ========================================================================
    # ЧАСТЬ 1: ЧТЕНИЕ ДАННЫХ (GET запросы)
    # ========================================================================

    def get_list(
        self,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Get list of prepaid cards with pagination.

        Args:
            page: Page number (1-indexed). Optional.
            limit: Number of items per page. Optional.

        Returns:
            API response with cards list:
            {
                "status": "success",
                "data": {
                    "cards": [
                        {
                            "id": "card_123",
                            "maskedCardNumber": "**** 1234",
                            "currency": "USD",
                            "status": "active",
                            "externalCardId": "ext_123"
                        },
                        ...
                    ],
                    "page": 1,
                    "limit": 10
                }
            }

        Raises:
            HttpError: On API errors
            NetworkError: On network errors

        Example:
            >>> service = PrepaidCardsService(http_client)
            >>> response = service.get_list(page=1, limit=20)
            >>> cards = response["data"]["cards"]
        """
        # Собираем параметры (только те что указаны)
        params: Dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if limit is not None:
            params["limit"] = limit

        # GET запрос к /external/api/prepaid-cards/list
        return self._get(
            url=Endpoints.prepaid_cards.LIST,
            params=params if params else None,
        )

    def get_details(self, card_id: str) -> Dict[str, Any]:
        """Get detailed information about a prepaid card.

        Args:
            card_id: Card ID

        Returns:
            API response with card details including sensitive data:
            {
                "status": "success",
                "data": {
                    "id": "card_123",
                    "maskedCardNumber": "**** 1234",
                    "sensetive": {
                        "number": "4111111111111111",
                        "expire": "12/25",
                        "cvc": "123"
                    },
                    "currency": "USD",
                    "status": "active",
                    "externalCardId": "ext_123",
                    "balance": {
                        "value": 10000,
                        "currency": "USD"
                    }
                }
            }

        Raises:
            HttpError: On API errors (e.g., 404 if card not found)
            NetworkError: On network errors

        Warning:
            This method returns sensitive card data. Never log the response!

        Example:
            >>> response = service.get_details("card_123")
            >>> balance = response["data"]["balance"]["value"]
        """
        # GET запрос к /external/api/prepaid-cards/{id}
        return self._get(url=Endpoints.prepaid_cards.by_id(card_id))

    def get_transactions(
        self,
        card_id: str,
        page: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Get transaction history for a prepaid card.

        Args:
            card_id: Card ID
            page: Page number (1-indexed). Optional.
            limit: Number of items per page. Optional.

        Returns:
            API response with transactions:
            {
                "status": "success",
                "data": {
                    "transactions": [
                        {
                            "id": "tx_123",
                            "amount": 5000,
                            "currency": "USD",
                            "usdAmount": 5000,
                            "merchant": "Amazon",
                            "status": "completed",
                            "type": "purchase",
                            "date": "2024-01-01T12:00:00Z",
                            "transactionId": "ext_tx_123",
                            "declineReason": null
                        },
                        ...
                    ]
                }
            }

        Raises:
            HttpError: On API errors
            NetworkError: On network errors

        Example:
            >>> response = service.get_transactions("card_123", page=1, limit=50)
            >>> transactions = response["data"]["transactions"]
            >>> for tx in transactions:
            ...     print(f"{tx['merchant']}: ${tx['amount']:.2f}")
        """
        params: Dict[str, Any] = {}
        if page is not None:
            params["page"] = page
        if limit is not None:
            params["limit"] = limit

        # GET запрос к /external/api/prepaid-cards/{id}/transactions
        return self._get(
            url=Endpoints.prepaid_cards.transactions(card_id),
            params=params if params else None,
        )

    def get_sensitive(self, card_id: str) -> Dict[str, Any]:
        """Get sensitive card data (PAN, CVV, expiry).

        Args:
            card_id: Card ID

        Returns:
            API response with sensitive data:
            {
                "status": "success",
                "data": {
                    "number": "4111111111111111",
                    "expire": "12/25",
                    "cvc": "123"
                }
            }

        Raises:
            HttpError: On API errors
            NetworkError: On network errors

        Warning:
            ⚠️ NEVER LOG THIS DATA! This contains full card number and CVV.
            Only use this data when absolutely necessary and handle securely.

        Example:
            >>> response = service.get_sensitive("card_123")
            >>> # Show to authorized user only, don't log!
            >>> card_number = response["data"]["number"]
        """
        # GET запрос к /external/api/prepaid-cards/{id}/sensetive
        return self._get(url=Endpoints.prepaid_cards.sensitive(card_id))

    def get_spending_limits(self, card_id: str) -> Dict[str, Any]:
        """Get current spending limits for a card.

        Args:
            card_id: Card ID

        Returns:
            API response with limits:
            {
                "status": "success",
                "data": {
                    "ecommerce": {
                        "daily": {"limit": 50000, "used": 12000},
                        "monthly": {"limit": 200000, "used": 45000},
                        "transaction": {"limit": 20000}
                    },
                    "pos": {
                        "daily": {"limit": 30000, "used": 5000},
                        "monthly": {"limit": 150000, "used": 15000},
                        "transaction": {"limit": 15000}
                    }
                }
            }

        Raises:
            HttpError: On API errors
            NetworkError: On network errors

        Note:
            Amounts are in dollars.
            Example: 500 = $500.00

        Example:
            >>> response = service.get_spending_limits("card_123")
            >>> daily_limit = response["data"]["ecommerce"]["daily"]["limit"]
            >>> daily_used = response["data"]["ecommerce"]["daily"]["used"]
            >>> remaining = daily_limit - daily_used
            >>> print(f"Remaining today: ${remaining/100:.2f}")
        """
        # GET запрос к /external/api/prepaid-cards/{id}/limits
        return self._get(url=Endpoints.prepaid_cards.limits(card_id))

    # ========================================================================
    # ЧАСТЬ 2: СОЗДАНИЕ И УПРАВЛЕНИЕ КАРТАМИ (POST запросы)
    # ========================================================================

    def issue(
        self,
        type_id: str,
        first_name: str,
        last_name: str,
        initial_balance: int,
        label: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Issue a new prepaid card.

        Args:
            type_id: Card type ID (e.g., "standard", "premium")
            first_name: Cardholder first name
            last_name: Cardholder last name
            initial_balance: Initial balance in dollars (e.g., 100 = $100.00)
            label: Optional card label/description

        Returns:
            API response with issued card details:
            {
                "status": "success",
                "data": {
                    "card": {
                        "id": "card_123",
                        "cardNumber": "4111111111111111",
                        "cardExpire": "12/25",
                        "cardCVC": "123",
                        "cardBalance": 10000,
                        "currency": "USD",
                        "maskedCardNumber": "**** 1234",
                        "brand": "visa",
                        "label": "Employee card"
                    }
                }
            }

        Raises:
            HttpError: On API errors (e.g., insufficient funds, invalid type_id)
            NetworkError: On network errors

        Warning:
            Response contains sensitive card data (full number, CVV).
            Handle securely and don't log!

        Example:
            >>> response = service.issue(
            ...     type_id="standard",
            ...     first_name="John",
            ...     last_name="Doe",
            ...     initial_balance=50000,  # $500.00
            ...     label="Business expenses"
            ... )
            >>> card_id = response["data"]["card"]["id"]
            >>> masked_number = response["data"]["card"]["maskedCardNumber"]
        """
        # Собираем данные для запроса
        data: Dict[str, Any] = {
            "typeId": type_id,
            "firstName": first_name,
            "lastName": last_name,
            "initialBalance": initial_balance,
        }
        if label is not None:
            data["label"] = label

        # POST запрос к /external/api/prepaid-cards/issue
        return self._post(url=Endpoints.prepaid_cards.ISSUE, data=data)

    def reissue(self, card_id: str, initial_balance: int) -> Dict[str, Any]:
        """Reissue a prepaid card (e.g., if lost or stolen).

        Creates a new card with same settings but new number.

        Args:
            card_id: Original card ID to reissue
            initial_balance: Balance for new card in dollars

        Returns:
            API response with reissued card:
            {
                "status": "success",
                "data": {
                    "card": {
                        "id": "card_456",
                        "cardExpire": "12/26",
                        "cardBalance": 10000,
                        "currency": "USD",
                        "maskedCardNumber": "**** 5678",
                        "brand": "visa",
                        "label": "Reissued card"
                    }
                }
            }

        Raises:
            HttpError: On API errors
            NetworkError: On network errors

        Example:
            >>> # Original card was lost
            >>> response = service.reissue("card_123", initial_balance=0)
            >>> new_card_id = response["data"]["card"]["id"]
        """
        data = {
            "cardId": card_id,
            "initialBalance": initial_balance,
        }

        # POST запрос к /external/api/prepaid-cards/reissue
        return self._post(url=Endpoints.prepaid_cards.REISSUE, data=data)

    def freeze(self, card_id: str) -> Dict[str, Any]:
        """Freeze (temporarily block) a prepaid card.

        Card can be unfrozen later. No transactions will be allowed while frozen.

        Args:
            card_id: Card ID to freeze

        Returns:
            API response:
            {
                "status": "success",
                "message": "Card frozen successfully"
            }

        Raises:
            HttpError: On API errors (e.g., card already frozen)
            NetworkError: On network errors

        Example:
            >>> # Suspicious activity detected
            >>> response = service.freeze("card_123")
            >>> print(response["message"])
        """
        # POST запрос к /external/api/prepaid-cards/{id}/freeze
        return self._post(url=Endpoints.prepaid_cards.freeze(card_id))

    def unfreeze(self, card_id: str) -> Dict[str, Any]:
        """Unfreeze (unblock) a previously frozen prepaid card.

        Card will be active again and transactions will be allowed.

        Args:
            card_id: Card ID to unfreeze

        Returns:
            API response:
            {
                "status": "success",
                "message": "Card unfrozen successfully"
            }

        Raises:
            HttpError: On API errors (e.g., card not frozen)
            NetworkError: On network errors

        Example:
            >>> # False alarm, unfreeze
            >>> response = service.unfreeze("card_123")
        """
        # POST запрос к /external/api/prepaid-cards/{id}/unfreeze
        return self._post(url=Endpoints.prepaid_cards.unfreeze(card_id))

    def delete(self, card_id: str) -> Dict[str, Any]:
        """Delete a prepaid card permanently.

        This action cannot be undone. Card will be completely removed.

        Args:
            card_id: Card ID to delete

        Returns:
            API response:
            {
                "status": "success",
                "message": "Card deleted successfully"
            }

        Raises:
            HttpError: On API errors
            NetworkError: On network errors

        Warning:
            This is permanent! Card cannot be recovered after deletion.

        Example:
            >>> # Employee left company
            >>> response = service.delete("card_123")
        """
        # DELETE запрос к /external/api/prepaid-cards/{id}/delete
        return self._delete(url=Endpoints.prepaid_cards.delete(card_id))

    # ========================================================================
    # ЧАСТЬ 3: ОБНОВЛЕНИЕ НАСТРОЕК КАРТЫ (POST запросы)
    # ========================================================================

    def update_email(self, card_id: str, email: str) -> Dict[str, Any]:
        """Update email address associated with card.

        Args:
            card_id: Card ID
            email: New email address

        Returns:
            API response:
            {
                "status": "success",
                "message": "Email updated successfully"
            }

        Raises:
            HttpError: On API errors (e.g., invalid email format)
            NetworkError: On network errors

        Example:
            >>> response = service.update_email("card_123", "new@example.com")
        """
        data = {"email": email}
        # POST запрос к /external/api/prepaid-cards/{id}/email
        return self._post(url=Endpoints.prepaid_cards.email(card_id), data=data)

    def update_phone_number(self, card_id: str, phone: str) -> Dict[str, Any]:
        """Update phone number associated with card.

        Args:
            card_id: Card ID
            phone: New phone number (with country code, e.g., "+1234567890")

        Returns:
            API response:
            {
                "status": "success",
                "message": "Phone number updated successfully"
            }

        Raises:
            HttpError: On API errors (e.g., invalid phone format)
            NetworkError: On network errors

        Example:
            >>> response = service.update_phone_number("card_123", "+1234567890")
        """
        data = {"phone": phone}
        # POST запрос к /external/api/prepaid-cards/{id}/phone
        return self._post(url=Endpoints.prepaid_cards.phone(card_id), data=data)

    def set_pin(self, card_id: str, pin: str) -> Dict[str, Any]:
        """Set or change card PIN code.

        Args:
            card_id: Card ID
            pin: New PIN code (usually 4 digits)

        Returns:
            API response:
            {
                "status": "success",
                "message": "PIN set successfully"
            }

        Raises:
            HttpError: On API errors (e.g., invalid PIN format)
            NetworkError: On network errors

        Warning:
            PIN should be kept secure. Don't log or expose PIN codes.

        Example:
            >>> # User sets their PIN
            >>> response = service.set_pin("card_123", "1234")
        """
        data = {"pin": pin}
        # POST запрос к /external/api/prepaid-cards/{id}/pin
        return self._post(url=Endpoints.prepaid_cards.pin(card_id), data=data)

    def set_spending_limits(
        self, card_id: str, limit_type: str, limit: int
    ) -> Dict[str, Any]:
        """Set spending limits for a card.

        Args:
            card_id: Card ID
            limit_type: Type of limit (e.g., "ecommerce_daily", "pos_monthly")
            limit: Limit amount in dollars

        Returns:
            API response:
            {
                "status": "success",
                "data": {
                    "type": "ecommerce_daily",
                    "limit": 50000
                }
            }

        Raises:
            HttpError: On API errors
            NetworkError: On network errors

        Note:
            Limit types: ecommerce_daily, ecommerce_monthly, ecommerce_transaction,
                        pos_daily, pos_monthly, pos_transaction

        Example:
            >>> # Set daily ecommerce limit to $500
            >>> response = service.set_spending_limits(
            ...     "card_123",
            ...     limit_type="ecommerce_daily",
            ...     limit=50000
            ... )
        """
        data = {"type": limit_type, "limit": limit}
        # POST запрос к /external/api/prepaid-cards/{id}/limits
        return self._post(url=Endpoints.prepaid_cards.limits(card_id), data=data)

    # ========================================================================
    # ЧАСТЬ 4: ФИНАНСОВЫЕ ОПЕРАЦИИ (POST запросы с идемпотентностью)
    # ========================================================================

    def top_up(
        self,
        card_id: str,
        amount: int,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Top up (add funds to) a prepaid card.

        Args:
            card_id: Card ID
            amount: Amount to add in dollars (e.g., 100 = $100.00)
            idempotency_key: Optional idempotency key to prevent duplicate charges.
                           If network fails and you retry with same key, money won't
                           be added twice. Recommended for all financial operations.

        Returns:
            API response:
            {
                "status": "success",
                "message": "Card topped up successfully"
            }

        Raises:
            HttpError: On API errors (e.g., insufficient funds in source account)
            NetworkError: On network errors

        Important:
            Use idempotency_key for safety! If request fails due to network error,
            you can retry with same key without risk of double-charging.

        Example:
            >>> import uuid
            >>> # Generate unique key for this operation
            >>> key = str(uuid.uuid4())
            >>> try:
            ...     response = service.top_up(
            ...         "card_123",
            ...         amount=500,  # $500.00
            ...         idempotency_key=key
            ...     )
            ... except NetworkError:
            ...     # Safe to retry with same key!
            ...     response = service.top_up("card_123", 500, key)
        """
        data = {"amount": amount}

        # Добавляем idempotency key в заголовки если указан
        headers = None
        if idempotency_key:
            headers = {"Idempotency-Key": idempotency_key}

        # POST запрос к /external/api/prepaid-cards/{id}/topup
        return self._post(
            url=Endpoints.prepaid_cards.topup(card_id),
            data=data,
            headers=headers,
        )

    def withdraw_funds(
        self,
        card_id: str,
        amount: int,
        idempotency_key: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Withdraw funds from a prepaid card.

        Args:
            card_id: Card ID
            amount: Amount to withdraw in dollars (e.g., 100 = $100.00)
            idempotency_key: Optional idempotency key to prevent duplicate withdrawals

        Returns:
            API response:
            {
                "status": "success",
                "message": "Funds withdrawn successfully"
            }

        Raises:
            HttpError: On API errors (e.g., insufficient balance on card)
            NetworkError: On network errors

        Important:
            Use idempotency_key for safety! Prevents accidental double withdrawals.

        Example:
            >>> import uuid
            >>> response = service.withdraw_funds(
            ...     "card_123",
            ...     amount=200,  # $200.00
            ...     idempotency_key=str(uuid.uuid4())
            ... )
        """
        data = {"amount": amount}

        # Добавляем idempotency key в заголовки если указан
        headers = None
        if idempotency_key:
            headers = {"Idempotency-Key": idempotency_key}

        # POST запрос к /external/api/prepaid-cards/{id}/withdraw
        return self._post(
            url=Endpoints.prepaid_cards.withdraw(card_id),
            data=data,
            headers=headers,
        )

    def approve_transaction(
        self, card_id: str, action_id: str
    ) -> Dict[str, Any]:
        """Approve a transaction (e.g., for 3D Secure authentication).

        When a transaction requires additional authentication (3DS),
        you'll receive a webhook with an action_id. Use this method
        to approve the transaction.

        Args:
            card_id: Card ID
            action_id: Action ID from webhook notification

        Returns:
            API response:
            {
                "status": "success",
                "message": "Transaction approved"
            }

        Raises:
            HttpError: On API errors (e.g., invalid action_id)
            NetworkError: On network errors

        Example:
            >>> # Received webhook: {"actionId": "act_abc123", "cardId": "card_123"}
            >>> response = service.approve_transaction(
            ...     card_id="card_123",
            ...     action_id="act_abc123"
            ... )
            >>> # Transaction will now proceed
        """
        data = {"actionId": action_id}

        # POST запрос к /external/api/prepaid-cards/{id}/transactions/approve
        return self._post(
            url=Endpoints.prepaid_cards.approve_transaction(card_id),
            data=data,
        )

    def generate_topup_address(
        self, card_id: str, currency: str, network: str
    ) -> Dict[str, Any]:
        """Generate cryptocurrency address for card top-up.

        Creates a unique crypto address that can be used to top up
        the card with cryptocurrency. Funds sent to this address will
        be automatically converted and added to the card balance.

        Args:
            card_id: Card ID
            currency: Cryptocurrency code (e.g., "BTC", "ETH", "USDT")
            network: Blockchain network (e.g., "BTC", "ETH", "TRC20", "ERC20")

        Returns:
            API response with address and QR code:
            {
                "status": "success",
                "data": {
                    "address": "0x1234567890abcdef...",
                    "network": "TRC20",
                    "currency": "USDT",
                    "qrImage": "data:image/png;base64,...",
                    "amount": {
                        "min": 1000,
                        "max": 1000000,
                        "fee": 50
                    }
                }
            }

        Raises:
            HttpError: On API errors (e.g., unsupported currency/network)
            NetworkError: On network errors

        Note:
            - Address is unique and linked to this card
            - QR code can be displayed for easy scanning
            - Min/max amounts and fees are in dollars of card currency
            - Funds are automatically converted at market rate

        Example:
            >>> # Generate USDT address on TRC20 network
            >>> response = service.generate_topup_address(
            ...     card_id="card_123",
            ...     currency="USDT",
            ...     network="TRC20"
            ... )
            >>> address = response["data"]["address"]
            >>> qr_code = response["data"]["qrImage"]
            >>> min_amount = response["data"]["amount"]["min"]
            >>> # Display QR code to user, they send USDT to address
        """
        params = {"currency": currency, "network": network}

        # GET запрос к /external/api/prepaid-cards/{id}/address
        # (это GET потому что генерирует новый адрес каждый раз)
        return self._get(
            url=Endpoints.prepaid_cards.address(card_id),
            params=params,
        )
