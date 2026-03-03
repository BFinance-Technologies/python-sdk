"""Configuration for BFinance SDK."""

from dataclasses import dataclass, field
from typing import Dict, Literal, Optional, Protocol


# Type aliases
HttpLogLevel = Literal["none", "error", "info", "debug"]


class HttpLogger(Protocol):
    """Protocol for logger interface (compatible with standard logging.Logger)."""

    def debug(self, msg: str, *args, **kwargs) -> None:
        """Log debug message."""
        ...

    def info(self, msg: str, *args, **kwargs) -> None:
        """Log info message."""
        ...

    def warning(self, msg: str, *args, **kwargs) -> None:
        """Log warning message."""
        ...

    def error(self, msg: str, *args, **kwargs) -> None:
        """Log error message."""
        ...


@dataclass
class HttpLoggingConfig:
    """HTTP logging configuration.

    Attributes:
        level: Logging level (none, error, info, debug)
        logger: Logger instance (defaults to standard logging)
        include_body: Include request/response body in logs
        include_headers: Include headers in logs
    """

    level: HttpLogLevel = "none"
    logger: Optional[HttpLogger] = None
    include_body: bool = False
    include_headers: bool = False


@dataclass
class BFinanceConfig:
    """BFinance SDK configuration.

    Attributes:
        api_token: API token for authentication (required)
        timeout_ms: Request timeout in milliseconds (default: 3000)
        headers: Additional headers to include in all requests
        logging: Logging configuration
        base_url: Override base URL (for testing, default: https://business.bfinance.app)

    Example:
        >>> config = BFinanceConfig(
        ...     api_token="your-token-here",
        ...     timeout_ms=5000,
        ...     logging=HttpLoggingConfig(level="info")
        ... )
    """

    api_token: str
    timeout_ms: int = 3000
    headers: Dict[str, str] = field(default_factory=dict)
    logging: Optional[HttpLoggingConfig] = None
    base_url: str = "https://business.bfinance.app"

    def __post_init__(self):
        """Validate configuration after initialization."""
        if not self.api_token:
            raise ValueError("api_token is required")

        if self.timeout_ms <= 0:
            raise ValueError("timeout_ms must be positive")

        # Initialize logging config if not provided
        if self.logging is None:
            self.logging = HttpLoggingConfig()
