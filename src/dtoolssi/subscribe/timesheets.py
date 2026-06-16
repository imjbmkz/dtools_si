# dtoolssi/subscribe/timesheets.py
from typing import Any, Dict, Optional

from ..client import DToolsSI


class SubscribeTimeSheetsAPI(DToolsSI):

    def get_timesheets(
        self,
        clients: Optional[list[int]] = None,
        include_imported: bool = False,
        search_text: Optional[str] = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
    ) -> dict:
        """
        Get time sheets published by a SI user.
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

        return self._request("GET", "/Subscribe/TimeSheets", params=params)

    def get_timesheet(self, timesheet_id: int) -> dict:
        """
        Get a time sheet for a given time sheet id
        """
        params = {"id": timesheet_id}
        return self._request("GET", "/Subscribe/TimeSheets", params=params)
    
    def mark_timesheet_as_imported(self, timesheet_id: int) -> dict:
        """
        Mark a time sheet as imported for a given time sheet id
        """
        params = {"id": timesheet_id}
        return self._request("PUT", "/Subscribe/TimeSheets/MarkAsImported", params=params)