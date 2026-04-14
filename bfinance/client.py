"""Main BFinance SDK client."""

from .config import BFinanceConfig
from .http.client import HttpClient
from .services.balance import BalanceService
from .services.budget_cards import BudgetCardsService
from .services.customers import CustomersService
from .services.disputes import DisputesService
from .services.esim import EsimService
from .services.finance import FinanceService
from .services.physical_cards import PhysicalCardsService
from .services.prepaid_cards import PrepaidCardsService
from .services.utils import UtilsService
from .services.virtual_accounts import VirtualAccountsService


class BFinance:
    """Main BFinance SDK client.

    This is the primary entry point for using the BFinance SDK.
    It initializes all service modules and provides access to them.

    Attributes:
        prepaid_cards: PrepaidCardsService for managing prepaid cards
        budget_cards: BudgetCardsService for managing budget cards
        physical_cards: PhysicalCardsService for ordering/activating physical cards
        customers: CustomersService for managing customer accounts
        virtual_accounts: VirtualAccountsService for virtual bank accounts
        disputes: DisputesService for handling transaction disputes
        esim: EsimService for eSIM/mobile data packages
        utils: UtilsService for utility functions (validation, lookups)

    Example:
        >>> from bfinance import BFinance
        >>>
        >>> # Initialize client
        >>> client = BFinance(api_token="sk_test_...")
        >>>
        >>> # Use services
        >>> cards = client.prepaid_cards.get_list(page=1, limit=10)
        >>> customer = client.customers.get_by_id("cust_123")
        >>> packages = client.esim.get_country_packages("US")
    """

    def __init__(
        self,
        api_token: str,
        timeout_ms: int = 3000,
        base_url: str = "https://business.bfinance.app",
        **config_kwargs,
    ):
        """Initialize BFinance client.

        Args:
            api_token: API token for authentication (required)
            timeout_ms: Request timeout in milliseconds (default: 3000)
            base_url: Override base URL (for testing, default: production URL)
            **config_kwargs: Additional configuration options (logging, headers, etc.)
                See BFinanceConfig for all available options.

        Example:
            >>> # Simple initialization
            >>> client = BFinance(api_token="sk_test_...")
            >>>
            >>> # With custom timeout and logging
            >>> from bfinance.config import HttpLoggingConfig
            >>> client = BFinance(
            ...     api_token="sk_test_...",
            ...     timeout_ms=5000,
            ...     logging=HttpLoggingConfig(level="info")
            ... )
        """
        # Create configuration
        config = BFinanceConfig(
            api_token=api_token,
            timeout_ms=timeout_ms,
            base_url=base_url,
            **config_kwargs,
        )

        # Create HTTP client (shared by all services)
        http = HttpClient(config)

        # Initialize all service modules
        self.prepaid_cards = PrepaidCardsService(http)
        self.budget_cards = BudgetCardsService(http)
        self.physical_cards = PhysicalCardsService(http)
        self.customers = CustomersService(http)
        self.virtual_accounts = VirtualAccountsService(http)
        self.disputes = DisputesService(http)
        self.esim = EsimService(http)
        self.utils = UtilsService(http)
        self.balance = BalanceService(http)
        self.finance = FinanceService(http)
