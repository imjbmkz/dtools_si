# dtoolssi/client.py
from __future__ import annotations

import requests
from typing import Any, Dict, Optional
from abc import ABC, abstractmethod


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
    
class DToolsObject(ABC):
    """
    Abstract base class for D-Tools SI objects.
    """

    def __init__(self, api_key: str, timeout: int = 60) -> None:
        self.api_key = api_key
        self.timeout = timeout
        self.headers = {
            "X-DTSI-ApiKey": api_key,   # Required authentication header
            "Content-Type": "application/json"
        }

    