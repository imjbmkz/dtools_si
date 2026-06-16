# dtoolssi/subscribe/timesheets.py
from typing import Any, Dict, Optional

from ..client import DToolsSI


class SubscribeServiceOrdersAPI(DToolsSI):

    def get_service_orders(
        self,
        clients: list[str] = None,
        progresses: list[str] = None,
        include_imported: bool = False,
        search_text: str = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
    ) -> dict:
        """
        Get service order published by a SI user.
        """
        params = {
            "includeImported": include_imported,
            "searchText": search_text,
            "includeDeleted": include_deleted,
            "pageNumber": page_number,
            "pageSize": page_size,
        }

        if clients:
            for i, v in enumerate(clients):
                params[f"clients[{i}]"] = v

        if progresses:
            for i, v in enumerate(progresses):
                params[f"progresses[{i}]"] = v

        return self._request("GET", "/Subscribe/ServiceOrders", params=params)
    
    def get_service_order(self, service_order_id: str):
        """Get a service order for a given service order id.
        """
        params = {"id": service_order_id}
        return self._request("GET", "/Subscribe/ServiceOrders", params=params)

    def get_mobile_install_site_notes(self, service_order_id: str):
        """
        Get Mobile Install service order site notes for a given service order id
        """
        params = {"id": service_order_id}
        return self._request("GET", "/Subscribe/ServiceOrder/GetMobileInstallSiteNotes", params=params)
    
    def mark_service_order_as_imported(self, service_order_id: str) -> Any:
        """
        Mark a service order as imported for a given service order id.
        """
        params = {"id": service_order_id}
        return self._request("PUT", "/Subscribe/ServiceOrders/MarkAsImported", params=params)