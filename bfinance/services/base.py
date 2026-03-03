"""Base service class for all BFinance API services."""

from typing import Any, Dict, Optional

from ..http.client import HttpClient


class BaseService:
    """Base class for all service classes.

    Provides common HTTP methods (GET, POST, DELETE) that are used by
    all service implementations. Each service inherits from this class
    and uses these methods to make API requests.

    Attributes:
        http: HTTP client instance for making requests
    """

    def __init__(self, http: HttpClient):
        """Initialize base service.

        Args:
            http: HTTP client instance
        """
        self.http = http

    def _get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> Any:
        """Make GET request.

        Args:
            url: URL path (relative to base URL)
            params: Query parameters
            headers: Additional headers

        Returns:
            Response data (parsed JSON)

        Raises:
            HttpError: On HTTP errors
            NetworkError: On network errors
        """
        return self.http.request(
            method="GET",
            url=url,
            params=params,
            headers=headers,
        )

    def _post(
        self,
        url: str,
        data: Optional[Any] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> Any:
        """Make POST request.

        Args:
            url: URL path (relative to base URL)
            data: Request body (will be JSON encoded)
            headers: Additional headers

        Returns:
            Response data (parsed JSON)

        Raises:
            HttpError: On HTTP errors
            NetworkError: On network errors
        """
        return self.http.request(
            method="POST",
            url=url,
            data=data,
            headers=headers,
        )

    def _delete(
        self,
        url: str,
        headers: Optional[Dict[str, str]] = None,
    ) -> Any:
        """Make DELETE request.

        Args:
            url: URL path (relative to base URL)
            headers: Additional headers

        Returns:
            Response data (parsed JSON)

        Raises:
            HttpError: On HTTP errors
            NetworkError: On network errors
        """
        return self.http.request(
            method="DELETE",
            url=url,
            headers=headers,
        )
