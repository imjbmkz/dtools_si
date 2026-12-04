# dtoolssi/subscribe/timesheets.py
from typing import Any, Dict, Optional

from ..client import DToolsSI


class SubscribeTasksAPI(DToolsSI):

    resource = "/Subscribe/Tasks"

    def get_tasks(
        self,
        clients: list[str] = None,
        progresses: list[str] = None,
        project_id: str = None,
        include_imported: bool = False,
        include_archived: bool = False,
        search_text: str = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
    ) -> dict:
        """
        Get tasks published by a SI user.
        """
        return self._get_resource(
            resource = self.resource,
            clients = clients,
            progresses = progresses,
            project_id = project_id,
            include_imported = include_imported,
            include_archived = include_archived,
            search_text = search_text,
            include_deleted = include_deleted,
            page_number = page_number,
            page_size = page_size,
        )
    
    def get_task(self, task_id: str):
        """Get a task for a given task id.
        """
        return self._get_resource_id(
            resource = self.resource,
            id = task_id,
        )

    def get_mobile_install_site_notes(self, task_id: str):
        """
        Get Mobile Install task site notes for a given task id
        """
        return self._get_resource_id(
            resource = self.resource.replace("Tasks", "Task") + "/GetMobileInstallSiteNotes",
            id = task_id,
        )
    
    def get_tasks_by_project(self, project_id: str):
        """
        Get a tasks for a given project id.
        """
        return self._get_resource_id(
            resource = self.resource,
            id = None,
            projectId = project_id
        )

    def mark_task_as_imported(self, task_id: str) -> Any:
        """
        Mark a task as imported for a given task id.
        """
        return self._mark_as_imported(
                resource = self.resource.replace("Tasks", "Task"),
                id = task_id,
            )