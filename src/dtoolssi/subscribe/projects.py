# dtoolssi/subscribe/projects.py
# import pandas as pd
from typing import Any

from dtoolssi.client import DToolsSI
from dtoolssi.utils import remove_none_values

class SubscribeProjectsAPI(DToolsSI):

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
        as_frame: bool = False,
    ) -> dict:
        """
        Get projects and change orders published by a SI user.
        """
        params = {
            "includeImported": include_imported,
            "includeArchived": include_archived,
            "searchText": search_text,
            "includeDeleted": include_deleted,
            "pageNumber": page_number,
            "pageSize": page_size,
            "projectNumber": project_number,
        }

        if clients:
            for i, v in enumerate(clients):
                params[f"clients[{i}]"] = v

        if progresses:
            for i, v in enumerate(progresses):
                params[f"progresses[{i}]"] = v

        params_no_none = remove_none_values(params)

        response = self._request("GET", "/Subscribe/Projects", params=params_no_none)

        # if as_frame:
        #     return pd.DataFrame(response.json()["Projects"])

        return response

    def get_project(
            self, 
            project_id: str, 
            co_number: int = None, 
            aggregate_by: str = None, 
            get_adjustments_by_item: bool = None,
            as_frame: bool = False,
        ) -> Any:
        """
        Get a specific project or change order for a given project id published by a SI user.
        """
        params = {
            "id": project_id,
            "coNumber": co_number,
            "aggregateBy": aggregate_by,
            "getAdjustmentsByItem": get_adjustments_by_item,
        }
        params_no_none = remove_none_values(params)
        
        response = self._request("GET", "/Subscribe/Projects", params=params_no_none)
        # if as_frame:
        #     return pd.DataFrame(response.json())
        return response

    def get_project_comments(self, project_id: str, page_number: int = 1, page_size: int = 50) -> Any:
        """
        Get project comments published by a SI user.
        """
        params = {"id": project_id, "pageNumber": page_number, "pageSize": page_size}
        params_no_none = remove_none_values(params)
        return self._request("GET", "/Subscribe/Projects/GetProjectComments", params=params_no_none)
    
    def mark_project_as_imported(self, project_id: str, co_number: int = None) -> Any:
        """
        Mark a project or change order as imported for a given project id.
        """
        params = {"id": project_id, "coNumber": co_number}
        params_no_none = remove_none_values(params)
        return self._request("PUT", "/Subscribe/Projects/MarkAsImported", params=params_no_none)