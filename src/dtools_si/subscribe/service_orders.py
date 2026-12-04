# dtoolssi/subscribe/timesheets.py
from typing import Any, Dict, Optional

from ..client import DToolsSI


class SubscribeServiceOrdersAPI(DToolsSI):

    resource = "/Subscribe/ServiceOrders"

    def get_service_orders(
        self,
        clients: list[str] = None,
        progresses: list[str] = None,
        include_imported: bool = False,
        include_archived: bool = False,
        search_text: str = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
    ) -> dict:
        """
        Get service order published by a SI user.
        """
        return self._get_resource(
            resource = self.resource,
            clients = clients,
            progresses = progresses,
            include_imported = include_imported,
            include_archived = include_archived,
            search_text = search_text,
            include_deleted = include_deleted,
            page_number = page_number,
            page_size = page_size,
        )
    
    def get_service_order(self, service_order_id: str):
        """Get a service order for a given service order id.
        """
        return self._get_resource_id(
            resource = self.resource,
            id = service_order_id,
        )

    def get_mobile_install_site_notes(self, service_order_id: str):
        """
        Get Mobile Install service order site notes for a given service order id
        """
        return self._get_resource_id(
            resource = "/Subscribe/ServiceOrder/GetMobileInstallSiteNotes",
            id = service_order_id,
        )
    
    def mark_service_order_as_imported(self, service_order_id: str) -> Any:
        """
        Mark a service order as imported for a given service order id.
        """
        return self._mark_as_imported(
            resource = self.resource,
            id = service_order_id,
        )