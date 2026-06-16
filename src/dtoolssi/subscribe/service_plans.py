# dtoolssi/subscribe/timesheets.py
from typing import Any, Dict, Optional

from ..client import DToolsSI


class SubscribeServicePlansAPI(DToolsSI):

    def get_service_plans(
        self,
        clients: list[str] = None,
        statuses: list[str] = None,
        include_imported: bool = False,
        search_text: str = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
    ) -> dict:
        """
        Get service plans published by a SI user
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

        if statuses:
            for i, v in enumerate(statuses):
                params[f"statuses[{i}]"] = v

        return self._request("GET", "/Subscribe/ServicePlans", params=params)
    
    def get_service_plan(self, service_plan_id: str):
        """Get a service plan for a given service plan id.
        """
        params = {"id": service_plan_id}
        return self._request("GET", "/Subscribe/ServicePlans", params=params)
    
    def mark_service_plan_as_imported(self, service_plan_id: str) -> Any:
        """
        Mark a service plan as imported for a given service plan id.
        """
        params = {"id": service_plan_id}
        return self._request("PUT", "/Subscribe/ServicePlans/MarkAsImported", params=params)