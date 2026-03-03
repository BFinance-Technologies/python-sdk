"""HTTP client for BFinance SDK."""

import logging
import time
import uuid
from typing import Any, Dict, Optional, TypeVar, Union

import requests
from requests.exceptions import RequestException, Timeout

from ..config import BFinanceConfig, HttpLogLevel, HttpLogger
from .errors import HttpError, NetworkError

T = TypeVar("T")


def _gen_request_id() -> str:
    """Generate unique request ID for tracking."""
    return uuid.uuid4().hex[:8]


def _is_level_enabled(current: HttpLogLevel, needed: HttpLogLevel) -> bool:
    """Check if logging level is enabled."""
    levels = {"none": 0, "error": 1, "info": 2, "debug": 3}
    return levels[current] >= levels[needed]


class HttpClient:
    """HTTP client with logging, error handling, and retry logic.

    This client wraps requests library and provides:
    - Automatic Bearer token authentication
    - Request/response logging with unique IDs
    - Error handling (HttpError, NetworkError)
    - Timeout management
    """

    def __init__(self, config: BFinanceConfig):
        """Initialize HTTP client.

        Args:
            config: BFinance SDK configuration
        """
        self.base_url = config.base_url
        self.timeout_seconds = config.timeout_ms / 1000.0

        # Setup session with default headers
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {config.api_token}",
                **config.headers,
            }
        )

        # Logging configuration
        self.log_level = config.logging.level if config.logging else "none"
        self.logger: HttpLogger = (
            config.logging.logger if config.logging and config.logging.logger else logging.getLogger("bfinance")
        )
        self.include_body = config.logging.include_body if config.logging else False
        self.include_headers = config.logging.include_headers if config.logging else False

    def request(
        self,
        method: str,
        url: str,
        data: Optional[Any] = None,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> Any:
        """Make HTTP request with logging and error handling.

        Args:
            method: HTTP method (GET, POST, DELETE, etc)
            url: URL path (will be prefixed with base_url)
            data: Request body (will be JSON encoded)
            params: Query parameters
            headers: Additional headers for this request

        Returns:
            Response data (parsed JSON)

        Raises:
            HttpError: On HTTP errors (4xx, 5xx)
            NetworkError: On network/connection errors
        """
        request_id = _gen_request_id()
        full_url = f"{self.base_url}{url}"
        started_at = time.time()

        # Merge headers
        req_headers = {**self.session.headers, **(headers or {})}

        # Log request
        if _is_level_enabled(self.log_level, "info"):
            self.logger.info(f"[BFinance SDK] -> {method} {full_url} (#{request_id})")

        if _is_level_enabled(self.log_level, "debug"):
            debug_info: Dict[str, Any] = {"params": params}
            if self.include_body:
                debug_info["data"] = data
            if self.include_headers:
                debug_info["headers"] = dict(req_headers)
            self.logger.debug(f"[BFinance SDK] request details (#{request_id})", extra=debug_info)

        try:
            # Make request
            response = self.session.request(
                method=method,
                url=full_url,
                json=data,
                params=params,
                headers=headers,  # Session headers already applied
                timeout=self.timeout_seconds,
            )

            # Calculate duration
            duration_ms = int((time.time() - started_at) * 1000)

            # Log response
            if _is_level_enabled(self.log_level, "info"):
                self.logger.info(
                    f"[BFinance SDK] <- {response.status_code} {method} {url} "
                    f"(#{request_id}) {duration_ms}ms"
                )

            if _is_level_enabled(self.log_level, "debug"):
                debug_info = {}
                if self.include_body:
                    try:
                        debug_info["data"] = response.json()
                    except Exception:
                        debug_info["data"] = response.text
                if self.include_headers:
                    debug_info["headers"] = dict(response.headers)
                self.logger.debug(
                    f"[BFinance SDK] response details (#{request_id})", extra=debug_info
                )

            # Check HTTP status
            response.raise_for_status()

            # Parse JSON
            try:
                body = response.json()
            except ValueError:
                # Non-JSON response
                return response.text

            # Check for API-level error
            if isinstance(body, dict) and body.get("status") == "error":
                message = body.get("message", "API error")
                raise HttpError(message, response.status_code, body)

            return body

        except requests.HTTPError as e:
            # HTTP error (4xx, 5xx)
            if _is_level_enabled(self.log_level, "error"):
                error_msg = f"[BFinance SDK] !! {e.response.status_code if e.response else 'HTTP'} {method} {url} (#{request_id})"
                self.logger.error(error_msg)

            # Try to extract message from response
            message = str(e)
            response_data = None
            status_code = None

            if e.response is not None:
                status_code = e.response.status_code
                try:
                    response_data = e.response.json()
                    if isinstance(response_data, dict) and "message" in response_data:
                        message = response_data["message"]
                except Exception:
                    pass

            raise HttpError(message, status_code, response_data)

        except Timeout as e:
            # Timeout error
            if _is_level_enabled(self.log_level, "error"):
                self.logger.error(f"[BFinance SDK] !! TIMEOUT {method} {url} (#{request_id})")
            raise NetworkError(f"Request timeout after {self.timeout_seconds}s", e)

        except RequestException as e:
            # Other network errors
            if _is_level_enabled(self.log_level, "error"):
                self.logger.error(f"[BFinance SDK] !! NET {method} {url} (#{request_id})")
            raise NetworkError("Network error", e)

        except HttpError:
            # Re-raise HttpError as-is
            raise

        except Exception as e:
            # Unexpected error
            if _is_level_enabled(self.log_level, "error"):
                self.logger.error(f"[BFinance SDK] !! ERROR {method} {url} (#{request_id}) - {type(e).__name__}: {e}")
            raise NetworkError(f"Unexpected error: {e}", e)
