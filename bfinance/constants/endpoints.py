"""API endpoint constants for BFinance SDK.

All API endpoints are defined here as constants to avoid hardcoding URLs
throughout the codebase and make it easier to update if endpoints change.
"""

from typing import Final
from urllib.parse import quote

# API prefix for all endpoints
API_PREFIX: Final[str] = "/external/api"


class PrepaidCardsEndpoints:
    """Endpoints for prepaid cards operations."""

    LIST = f"{API_PREFIX}/prepaid-cards/list"
    ISSUE = f"{API_PREFIX}/prepaid-cards/issue"
    REISSUE = f"{API_PREFIX}/prepaid-cards/reissue"

    @staticmethod
    def by_id(card_id: str) -> str:
        """Get prepaid card details endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}"

    @staticmethod
    def transactions(card_id: str) -> str:
        """Get prepaid card transactions endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/transactions"

    @staticmethod
    def sensitive(card_id: str) -> str:
        """Get prepaid card sensitive data endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/sensetive"

    @staticmethod
    def freeze(card_id: str) -> str:
        """Freeze prepaid card endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/freeze"

    @staticmethod
    def unfreeze(card_id: str) -> str:
        """Unfreeze prepaid card endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/unfreeze"

    @staticmethod
    def delete(card_id: str) -> str:
        """Delete prepaid card endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/delete"

    @staticmethod
    def email(card_id: str) -> str:
        """Update prepaid card email endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/email"

    @staticmethod
    def phone(card_id: str) -> str:
        """Update prepaid card phone endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/phone"

    @staticmethod
    def pin(card_id: str) -> str:
        """Set prepaid card PIN endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/pin"

    @staticmethod
    def topup(card_id: str) -> str:
        """Top up prepaid card endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/topup"

    @staticmethod
    def withdraw(card_id: str) -> str:
        """Withdraw funds from prepaid card endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/withdraw"

    @staticmethod
    def approve_transaction(card_id: str) -> str:
        """Approve prepaid card transaction endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/transactions/approve"

    @staticmethod
    def address(card_id: str) -> str:
        """Generate top-up address for prepaid card endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/address"

    @staticmethod
    def limits(card_id: str) -> str:
        """Get/set prepaid card spending limits endpoint."""
        return f"{API_PREFIX}/prepaid-cards/{quote(card_id, safe='')}/limits"


class BudgetCardsEndpoints:
    """Endpoints for budget cards operations."""

    ISSUE = f"{API_PREFIX}/budget-cards/issue"

    @staticmethod
    def by_id(card_id: str) -> str:
        """Get budget card details endpoint."""
        return f"{API_PREFIX}/budget-cards/{quote(card_id, safe='')}"

    @staticmethod
    def freeze(card_id: str) -> str:
        """Freeze budget card endpoint."""
        return f"{API_PREFIX}/budget-cards/{quote(card_id, safe='')}/freeze"

    @staticmethod
    def unfreeze(card_id: str) -> str:
        """Unfreeze budget card endpoint."""
        return f"{API_PREFIX}/budget-cards/{quote(card_id, safe='')}/unfreeze"

    @staticmethod
    def delete(card_id: str) -> str:
        """Delete budget card endpoint."""
        return f"{API_PREFIX}/budget-cards/{quote(card_id, safe='')}/delete"

    @staticmethod
    def pin(card_id: str) -> str:
        """Set budget card PIN endpoint."""
        return f"{API_PREFIX}/budget-cards/{quote(card_id, safe='')}/pin"

    @staticmethod
    def email(card_id: str) -> str:
        """Update budget card email endpoint."""
        return f"{API_PREFIX}/budget-cards/{quote(card_id, safe='')}/email"

    @staticmethod
    def phone(card_id: str) -> str:
        """Update budget card phone endpoint."""
        return f"{API_PREFIX}/budget-cards/{quote(card_id, safe='')}/phone"

    @staticmethod
    def velocity(card_id: str) -> str:
        """Set budget card velocity limits endpoint."""
        return f"{API_PREFIX}/budget-cards/{quote(card_id, safe='')}/velocity"

    @staticmethod
    def sensitive(card_id: str) -> str:
        """Get budget card sensitive data endpoint."""
        return f"{API_PREFIX}/budget-cards/{quote(card_id, safe='')}/sensitive"


class PhysicalCardsEndpoints:
    """Endpoints for physical cards operations."""

    @staticmethod
    def order(card_id: str) -> str:
        """Order physical card endpoint."""
        return f"{API_PREFIX}/physical-cards/{quote(card_id, safe='')}/order"

    @staticmethod
    def activate(card_id: str) -> str:
        """Activate physical card endpoint."""
        return f"{API_PREFIX}/physical-cards/{quote(card_id, safe='')}/activate"


class CustomersEndpoints:
    """Endpoints for customers operations."""

    ENTRY = f"{API_PREFIX}/customers"
    SUMSUB = f"{API_PREFIX}/customers/sumsub"

    @staticmethod
    def by_id(customer_id: str) -> str:
        """Get customer by ID endpoint."""
        return f"{API_PREFIX}/customers/{quote(customer_id, safe='')}"

    @staticmethod
    def request_access(customer_id: str) -> str:
        """Request feature access for customer endpoint."""
        return f"{API_PREFIX}/customers/{quote(customer_id, safe='')}/request"


class VirtualAccountsEndpoints:
    """Endpoints for virtual accounts operations."""

    @staticmethod
    def list(customer_id: str) -> str:
        """List virtual accounts endpoint."""
        return f"{API_PREFIX}/virtual-account/{quote(customer_id, safe='')}"

    @staticmethod
    def eligibility(customer_id: str) -> str:
        """Check virtual account eligibility endpoint."""
        return f"{API_PREFIX}/virtual-account/{quote(customer_id, safe='')}/eligibility"

    @staticmethod
    def create(customer_id: str) -> str:
        """Create virtual account endpoint."""
        return f"{API_PREFIX}/virtual-account/{quote(customer_id, safe='')}/create"


class DisputesEndpoints:
    """Endpoints for disputes operations."""

    CREATE = f"{API_PREFIX}/disputes"

    @staticmethod
    def status(dispute_id: str) -> str:
        """Get dispute status endpoint."""
        return f"{API_PREFIX}/disputes/{quote(dispute_id, safe='')}/status"

    @staticmethod
    def cancel(dispute_id: str) -> str:
        """Cancel dispute endpoint."""
        return f"{API_PREFIX}/disputes/{quote(dispute_id, safe='')}/cancel"


class EsimEndpoints:
    """Endpoints for eSIM operations."""

    COUNTRIES = f"{API_PREFIX}/esim/countries"
    REGIONS = f"{API_PREFIX}/esim/regions"
    GLOBAL_PACKAGES = f"{API_PREFIX}/esim/packages/global"

    @staticmethod
    def country_packages(country: str) -> str:
        """Get eSIM packages for country endpoint."""
        return f"{API_PREFIX}/esim/packages/country/{quote(country, safe='')}"

    @staticmethod
    def regional_packages(region_id: str) -> str:
        """Get eSIM packages for region endpoint."""
        return f"{API_PREFIX}/esim/packages/regions/{quote(region_id, safe='')}"

    @staticmethod
    def package_details(package_id: str) -> str:
        """Get eSIM package details endpoint."""
        return f"{API_PREFIX}/esim/packages/{quote(package_id, safe='')}"

    @staticmethod
    def purchase(package_id: str) -> str:
        """Purchase eSIM package endpoint."""
        return f"{API_PREFIX}/esim/packages/{quote(package_id, safe='')}"

    @staticmethod
    def details(esim_id: str) -> str:
        """Get eSIM details endpoint."""
        return f"{API_PREFIX}/esim/details/{quote(esim_id, safe='')}"


class UtilsEndpoints:
    """Endpoints for utility operations."""

    MCC = f"{API_PREFIX}/utils/mcc"
    VALIDATE_IBAN = f"{API_PREFIX}/utils/validateIban"
    BANK_BY_SWIFT = f"{API_PREFIX}/utils/getBankBySwift"


class BalanceEndpoints:
    """Endpoints for balance operations."""

    GET = f"{API_PREFIX}/balance"


class FinanceEndpoints:
    """Endpoints for finance operations."""

    DEPOSIT = f"{API_PREFIX}/finance/deposit"


class Endpoints:
    """Main endpoints container with all API endpoints grouped by resource.

    Usage:
        from bfinance.constants.endpoints import Endpoints

        # Static endpoints
        url = Endpoints.prepaid_cards.LIST

        # Dynamic endpoints
        url = Endpoints.prepaid_cards.by_id("card_123")
        url = Endpoints.customers.request_access("customer_456")
    """

    prepaid_cards = PrepaidCardsEndpoints
    budget_cards = BudgetCardsEndpoints
    physical_cards = PhysicalCardsEndpoints
    customers = CustomersEndpoints
    virtual_accounts = VirtualAccountsEndpoints
    disputes = DisputesEndpoints
    esim = EsimEndpoints
    utils = UtilsEndpoints
    balance = BalanceEndpoints
    finance = FinanceEndpoints
