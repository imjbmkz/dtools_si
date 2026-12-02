"""
Async (asyncio) clients for the D-Tools SI API.

Requires the optional httpx dependency: pip install "dtools-si[async]"
"""
from dtools_si.aio.client import AsyncDToolsSI
from dtools_si.aio.paging import fetch_all_pages
from dtools_si.aio.subscribe import (
    AsyncSubscribeProjectsAPI,
    AsyncSubscribeServiceOrdersAPI,
    AsyncSubscribeServicePlansAPI,
    AsyncSubscribeTasksAPI,
    AsyncSubscribeTimeSheetsAPI,
)

__all__ = [
    "AsyncDToolsSI",
    "AsyncSubscribeProjectsAPI",
    "AsyncSubscribeServiceOrdersAPI",
    "AsyncSubscribeServicePlansAPI",
    "AsyncSubscribeTasksAPI",
    "AsyncSubscribeTimeSheetsAPI",
    "fetch_all_pages",
]
