# dtoolssi/subscribe/projects.py
# import pandas as pd
from typing import Any

from dtools_si.client import DToolsSI
from dtools_si.utils import remove_none_values

class SubscribeProjectsAPI(DToolsSI):

    resource = "/Subscribe/Projects"

    def get_projects(
        self,
        clients: list[str] = None,
        progresses: list[str] = None,
        include_imported: bool = False,
        include_archived: bool = False,
        search_text: str = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
        project_number: str = None,
    ) -> dict:
        """
        Get projects and change orders published by a SI user.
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
            project_number = project_number,
        )

    def get_project(
            self, 
            project_id: str, 
            co_number: int = None, 
            aggregate_by: str = None, 
            get_adjustments_by_item: bool = None,
        ) -> Any:
        """
        Get a specific project or change order for a given project id published by a SI user.
        """
        return self._get_resource_id(
            resource = self.resource,
            id = project_id,
            coNumber = co_number,
            aggregateBy = aggregate_by,
            getAdjustmentsByItem = get_adjustments_by_item,
        )

    def get_project_comments(self, project_id: str, page_number: int = 1, page_size: int = 50) -> Any:
        """
        Get project comments published by a SI user.
        """
        return self._get_resource_id(
            resource = self.resource + "/GetProjectComments",
            id = project_id,
            pageNumber = page_number,
            pageSize = page_size,
        )
    
    def mark_project_as_imported(self, project_id: str, co_number: int = None) -> Any:
        """
        Mark a project or change order as imported for a given project id.
        """
        return self._mark_as_imported(
            resource = self.resource,
            id = project_id,
            coNumber = co_number,
        )