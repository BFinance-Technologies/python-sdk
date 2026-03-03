"""eSIM service for purchasing mobile data packages."""

from typing import Any, Dict

from ..constants.endpoints import Endpoints
from .base import BaseService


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

    def get_country_packages(self, country: str) -> Dict[str, Any]:
        """Get available eSIM packages for a specific country.

        Args:
            country: Country code (e.g., "US", "GB", "FR")

        Returns:
            API response with available packages
        """
        return self._get(url=Endpoints.esim.country_packages(country))

    def get_global_packages(self) -> Dict[str, Any]:
        """Get global eSIM packages (work in multiple countries)."""
        return self._get(url=Endpoints.esim.GLOBAL_PACKAGES)

    def get_regional_packages(self, region_id: str) -> Dict[str, Any]:
        """Get eSIM packages for a specific region.

        Args:
            region_id: Region ID (e.g., "europe", "asia")

        Returns:
            API response with regional packages
        """
        return self._get(url=Endpoints.esim.regional_packages(region_id))

    def get_package_details(self, package_id: str) -> Dict[str, Any]:
        """Get detailed information about an eSIM package.

        Args:
            package_id: Package ID

        Returns:
            API response with package details (data, duration, price, etc.)
        """
        return self._get(url=Endpoints.esim.package_details(package_id))

    def purchase_package(
        self, package_id: str, **purchase_data: Any
    ) -> Dict[str, Any]:
        """Purchase an eSIM package.

        Args:
            package_id: Package ID to purchase
            **purchase_data: Purchase parameters (email, etc.)

        Returns:
            API response with eSIM activation details (QR code, instructions)
        """
        return self._post(
            url=Endpoints.esim.purchase(package_id), data=purchase_data
        )

    def get_esim_details(self, esim_id: str) -> Dict[str, Any]:
        """Get details of a purchased eSIM.

        Args:
            esim_id: eSIM ID

        Returns:
            API response with eSIM details and usage
        """
        return self._get(url=Endpoints.esim.details(esim_id))
