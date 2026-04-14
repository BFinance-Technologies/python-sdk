"""eSIM service for purchasing mobile data packages."""

from typing import Any, Dict, Optional

from ..constants.endpoints import Endpoints
from .base import BaseService


def _build_package_params(
    unlimited: Optional[str],
    sort_by: Optional[str],
    sort_type: Optional[str],
    page: Optional[int],
) -> Optional[Dict[str, Any]]:
    """Build query parameters dict for package listing endpoints.

    Returns ``None`` when no filters are provided so that no query string is sent.
    """
    params: Dict[str, Any] = {}
    if unlimited is not None:
        params["inlimited"] = unlimited
    if sort_by is not None:
        params["sortBy"] = sort_by
    if sort_type is not None:
        params["sortType"] = sort_type
    if page is not None:
        params["page"] = page
    return params or None


class EsimService(BaseService):
    """Service for eSIM operations.

    Provides mobile data packages for travelers. Users can purchase
    data plans for specific countries or regions and activate them via QR code.
    """

    def get_countries(self) -> Dict[str, Any]:
        """Get list of available countries for eSIM packages."""
        return self._get(url=Endpoints.esim.COUNTRIES)

    def get_regions(self) -> Dict[str, Any]:
        """Get list of available regions for eSIM packages."""
        return self._get(url=Endpoints.esim.REGIONS)

    def get_country_packages(
        self,
        country: str,
        unlimited: Optional[str] = None,
        sort_by: Optional[str] = None,
        sort_type: Optional[str] = None,
        page: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Get available eSIM packages for a specific country.

        Args:
            country: Country code (e.g., "US", "GB", "FR")
            unlimited: ``"true"`` / ``"false"`` to filter by unlimited packages
            sort_by: Field to sort by (e.g. ``"price"``)
            sort_type: ``"asc"`` or ``"desc"``
            page: 1-based page number

        Returns:
            API response with available packages
        """
        return self._get(
            url=Endpoints.esim.country_packages(country),
            params=_build_package_params(unlimited, sort_by, sort_type, page),
        )

    def get_global_packages(
        self,
        unlimited: Optional[str] = None,
        sort_by: Optional[str] = None,
        sort_type: Optional[str] = None,
        page: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Get global eSIM packages (work in multiple countries)."""
        return self._get(
            url=Endpoints.esim.GLOBAL_PACKAGES,
            params=_build_package_params(unlimited, sort_by, sort_type, page),
        )

    def get_regional_packages(
        self,
        region_id: str,
        unlimited: Optional[str] = None,
        sort_by: Optional[str] = None,
        sort_type: Optional[str] = None,
        page: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Get eSIM packages for a specific region.

        Args:
            region_id: Region ID (e.g., "europe", "asia")
            unlimited: ``"true"`` / ``"false"``
            sort_by: Field to sort by
            sort_type: ``"asc"`` or ``"desc"``
            page: 1-based page number

        Returns:
            API response with regional packages
        """
        return self._get(
            url=Endpoints.esim.regional_packages(region_id),
            params=_build_package_params(unlimited, sort_by, sort_type, page),
        )

    def get_package_details(self, package_id: str) -> Dict[str, Any]:
        """Get detailed information about an eSIM package.

        Args:
            package_id: Package ID

        Returns:
            API response with package details (data, duration, price, etc.)
        """
        return self._get(url=Endpoints.esim.package_details(package_id))

    def purchase_package(
        self,
        package_id: str,
        external_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Purchase an eSIM package.

        Args:
            package_id: Package ID to purchase
            external_id: Your own reference ID for the purchase (optional)

        Returns:
            API response with purchased eSIM ID.
        """
        data: Dict[str, Any] = {}
        if external_id is not None:
            data["externalId"] = external_id
        return self._post(
            url=Endpoints.esim.purchase(package_id), data=data or None
        )

    def get_esim_details(self, esim_id: str) -> Dict[str, Any]:
        """Get details of a purchased eSIM.

        Args:
            esim_id: eSIM ID

        Returns:
            API response with eSIM details and usage
        """
        return self._get(url=Endpoints.esim.details(esim_id))
