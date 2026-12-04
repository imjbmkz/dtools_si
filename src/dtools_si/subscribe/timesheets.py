# dtoolssi/subscribe/timesheets.py
from typing import Any, Dict, Optional

from ..client import DToolsSI


class SubscribeTimeSheetsAPI(DToolsSI):

    resource = "/Subscribe/TimeSheets"

    def get_timesheets(
        self,
        clients: list[str] = None,
        include_imported: bool = False,
        include_archived: bool = False,
        search_text: str = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
    ) -> dict:
        """
        Get time sheets published by a SI user.
        """
        return self._get_resource(
            resource = self.resource,
            clients = clients,
            include_imported = include_imported,
            include_archived = include_archived,
            search_text = search_text,
            include_deleted = include_deleted,
            page_number = page_number,
            page_size = page_size,
        )

    def get_timesheet(self, timesheet_id: int) -> dict:
        """
        Get a time sheet for a given time sheet id
        """
        return self._get_resource_id(
            resource = self.resource,
            id = timesheet_id,
        )
    
    def mark_timesheet_as_imported(self, timesheet_id: int) -> dict:
        """
        Mark a time sheet as imported for a given time sheet id
        """
        return self._mark_as_imported(
            resource = self.resource,
            id = timesheet_id,
        )