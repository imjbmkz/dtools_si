# dtoolssi/subscribe/timesheets.py
from typing import Any, Dict, Optional

from ..client import DToolsSI


class SubscribeServicePlansAPI(DToolsSI):

    resource = "/Subscribe/ServicePlans"

    def get_service_plans(
        self,
        clients: list[str] = None,
        statuses: list[str] = None,
        include_imported: bool = False,
        include_archived: bool = False,
        search_text: str = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
    ) -> dict:
        """
        Get service plans published by a SI user
        """
        return self._get_resource(
                resource = self.resource,
                clients = clients,
                statuses = statuses,
                include_imported = include_imported,
                include_archived = include_archived,
                search_text = search_text,
                include_deleted = include_deleted,
                page_number = page_number,
                page_size = page_size,
            )
    
    def get_service_plan(self, service_plan_id: str):
        """Get a service plan for a given service plan id.
        """
        return self._get_resource_id(
            resource = self.resource,
            id = service_plan_id,
        )
    
    def mark_service_plan_as_imported(self, service_plan_id: str) -> Any:
        """
        Mark a service plan as imported for a given service plan id.
        """
        return self._mark_as_imported(
            resource = self.resource,
            id = service_plan_id,
        )