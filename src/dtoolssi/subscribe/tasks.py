# dtoolssi/subscribe/timesheets.py
from typing import Any, Dict, Optional

from ..client import DToolsSI


class SubscribeTasksAPI(DToolsSI):

    def get_tasks(
        self,
        clients: list[str] = None,
        progresses: list[str] = None,
        project_id: str = None,
        include_imported: bool = False,
        search_text: str = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
    ) -> dict:
        """
        Get tasks published by a SI user.
        """
        params = {
            "projectId": project_id,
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

        return self._request("GET", "/Subscribe/Tasks", params=params)
    
    def get_task(self, task_id: str):
        """Get a task for a given task id.
        """
        params = {"id": task_id}
        return self._request("GET", "/Subscribe/Tasks", params=params)

    def get_mobile_install_site_notes(self, task_id: str):
        """
        Get Mobile Install task site notes for a given task id
        """
        params = {"id": task_id}
        return self._request("GET", "/Subscribe/Tasks/GetMobileInstallSiteNotes", params=params)
    
    def get_tasks_by_project(self, project_id: str):
        """
        Get a tasks for a given project id.
        """
        params = {"projectId": project_id}
        return self._request("GET", "/Subscribe/Tasks", params=params)

    def mark_task_as_imported(self, task_id: str) -> Any:
        """
        Mark a task as imported for a given task id.
        """
        params = {"id": task_id}
        return self._request("PUT", "/Subscribe/Task/MarkAsImported", params=params)