# dtoolssi/client.py
from __future__ import annotations

import requests
from typing import Any, Dict, Optional
from abc import ABC, abstractmethod

from dtoolssi.utils import remove_none_values

class DToolsSIOLD:
    """
    Base client for interacting with the D-Tools SI API.
    """

    BASE_URL = "https://api.d-tools.com/SI"

    def __init__(self, api_key: str, timeout: int = 60) -> None:
        self.api_key = api_key
        self.timeout = timeout
        self.headers = {
            "X-DTSI-ApiKey": api_key,   # Required authentication header
            "Content-Type": "application/json"
        }

    def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> requests.Response:
        """ Generic method to make API requests to the D-Tools SI API. """
        url = f"{self.BASE_URL}{path}"
        response = requests.request(
            method=method,
            url=url,
            params=params,
            timeout=self.timeout,
            headers=self.headers
        )
        response.raise_for_status()
        return response
    
class DToolsSI:
    """
    Base client for interacting with the D-Tools SI API.
    """

    BASE_URL = "https://api.d-tools.com/SI"

    def __init__(self, api_key: str, timeout: int = 60) -> None:
        self.api_key = api_key
        self.timeout = timeout
        self.headers = {
            "X-DTSI-ApiKey": api_key,   # Required authentication header
            "Content-Type": "application/json"
        }

    def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> dict:
        """ Generic method to make API requests to the D-Tools SI API. """
        url = f"{self.BASE_URL}{path}"
        response = requests.request(
            method=method,
            url=url,
            params=params,
            timeout=self.timeout,
            headers=self.headers
        )
        response.raise_for_status()
        return response
    
    def _get_resource(
        self,
        resource: str,
        clients: list[str] = None,
        progresses: list[str] = None,
        statuses: list[str] = None,
        project_id: str = None,
        include_imported: bool = False,
        include_archived: bool = False,
        search_text: str = None,
        include_deleted: bool = False,
        page_number: int = 1,
        page_size: int = 50,
        project_number: str = None,
    ) -> requests.Response:

        params = {
            "includeImported": include_imported,
            "includeArchived": include_archived,
            "searchText": search_text,
            "includeDeleted": include_deleted,
            "pageNumber": page_number,
            "pageSize": page_size,
            "projectNumber": project_number,
            "projectId": project_id,
        }
        
        if clients:
            for i, v in enumerate(clients):
                params[f"clients[{i}]"] = v

        if progresses:
            for i, v in enumerate(progresses):
                params[f"progresses[{i}]"] = v

        if statuses:
            for i, v in enumerate(statuses):
                params[f"statuses[{i}]"] = v

        params_no_none = remove_none_values(params)

        return self._request("GET", resource, params=params_no_none)
    
    def _get_resource_id(
        self,
        resource: str,
        id: str | int,
        **other_params
    ) -> requests.Response:
        
        params = {"id": id}

        for key, value in other_params.items():
            params[key] = value
        
        params_no_none = remove_none_values(params)

        return self._request("GET", resource, params=params_no_none)
    
    def _mark_as_imported(
        self, 
        resource: str,
        id: str | int,
        **other_params
    ) -> requests.Response:
        
        params = {"id": id}

        for key, value in other_params.items():
            params[key] = value
        
        params_no_none = remove_none_values(params)

        return self._request("PUT", resource+"/MarkAsImported", params=params_no_none)