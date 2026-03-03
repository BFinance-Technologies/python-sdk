"""Common types and models used across BFinance SDK.

These types represent the standard API response formats and common parameters
used throughout the BFinance API.
"""

from datetime import datetime
from typing import Any, Dict, Generic, Literal, Optional, TypeVar, Union

try:
    from typing import TypedDict  # Python 3.8+
except ImportError:
    from typing_extensions import TypedDict  # Fallback for older versions

# Type variables for generic types
T = TypeVar("T")

# Type aliases
Id = str
"""Unique identifier (string)."""

ISODateTime = str
"""ISO 8601 datetime string (e.g., '2024-01-01T12:00:00Z')."""

DateResponse = Union[ISODateTime, datetime]
"""API date response - can be ISO string or datetime object."""


class PaginationParams(TypedDict, total=False):
    """Pagination parameters for list endpoints.

    Attributes:
        page: Page number (1-indexed)
        limit: Number of items per page

    Example:
        >>> params: PaginationParams = {"page": 1, "limit": 20}
    """

    page: int
    limit: int


class ApiSuccess(TypedDict, Generic[T]):
    """Successful API response.

    Attributes:
        status: Always "success"
        data: Response data (type varies by endpoint)
        message: Optional success message

    Example:
        >>> response: ApiSuccess = {
        ...     "status": "success",
        ...     "data": {"id": "123", "name": "John"},
        ...     "message": "Operation completed"
        ... }
    """

    status: Literal["success"]
    data: T
    message: Optional[str]


class ApiError(TypedDict, total=False):
    """Error API response.

    Attributes:
        status: Always "error"
        message: Error message
        errorId: Unique error identifier for tracking
        data: Additional error details

    Example:
        >>> response: ApiError = {
        ...     "status": "error",
        ...     "message": "Insufficient funds",
        ...     "errorId": "err_abc123",
        ...     "data": {"balance": 500, "required": 1000}
        ... }
    """

    status: Literal["error"]
    message: str
    errorId: str
    data: Any


# Union type for API responses
ApiResponse = Union[ApiSuccess[T], ApiError]
"""
API response - either success with data or error.

This is the standard format for all BFinance API responses.
"""


class MessageResponse(TypedDict):
    """Simple message response (success or error).

    Attributes:
        status: "success" or "error"
        message: Response message

    Example:
        >>> response: MessageResponse = {
        ...     "status": "success",
        ...     "message": "Card frozen successfully"
        ... }
    """

    status: Literal["success", "error"]
    message: str


# Helper function to check response type
def is_success_response(response: Dict[str, Any]) -> bool:
    """Check if API response is successful.

    Args:
        response: API response dictionary

    Returns:
        True if response status is "success", False otherwise

    Example:
        >>> response = {"status": "success", "data": {...}}
        >>> is_success_response(response)
        True
    """
    return response.get("status") == "success"


def is_error_response(response: Dict[str, Any]) -> bool:
    """Check if API response is an error.

    Args:
        response: API response dictionary

    Returns:
        True if response status is "error", False otherwise

    Example:
        >>> response = {"status": "error", "message": "Invalid input"}
        >>> is_error_response(response)
        True
    """
    return response.get("status") == "error"
