"""HTTP errors for BFinance SDK."""

from typing import Any, Optional


class BFinanceError(Exception):
    """Base exception for all BFinance SDK errors."""

    pass


class HttpError(BFinanceError):
    """HTTP error from API response.

    Raised when API returns an error response (4xx, 5xx) or
    when response contains {"status": "error"}.

    Attributes:
        message: Error message
        status_code: HTTP status code (if available)
        details: Additional error details from API response
    """

    def __init__(
        self,
        message: str,
        status_code: Optional[int] = None,
        details: Optional[Any] = None,
    ):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.details = details

    def __str__(self) -> str:
        if self.status_code:
            return f"HttpError ({self.status_code}): {self.message}"
        return f"HttpError: {self.message}"

    def __repr__(self) -> str:
        return (
            f"HttpError(message={self.message!r}, "
            f"status_code={self.status_code!r}, "
            f"details={self.details!r})"
        )


class NetworkError(BFinanceError):
    """Network error (connection issues, timeouts, etc).

    Raised when request fails due to network issues like:
    - Connection timeout
    - DNS resolution failure
    - Connection refused
    - SSL/TLS errors

    Attributes:
        message: Error message
        details: Additional error details (original exception)
    """

    def __init__(self, message: str, details: Optional[Any] = None):
        super().__init__(message)
        self.message = message
        self.details = details

    def __str__(self) -> str:
        return f"NetworkError: {self.message}"

    def __repr__(self) -> str:
        return f"NetworkError(message={self.message!r}, details={self.details!r})"
