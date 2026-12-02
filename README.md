# dtools-si

Python interface for the D-Tools System Integrator (SI) API.

## Overview

`dtools-si` provides a lightweight client for working with the D-Tools SI endpoints, including subscribe APIs for:

- Projects
- Service Orders
- Service Plans
- Time Sheets
- Tasks

The package is built around a shared base client that handles authentication, request headers, and common query parameters.

## Requirements

- Python 3.11+
- `requests==2.32.5`
- Optional, for async support: `httpx` (installed with the `async` extra)

## Installation

Install from source or from a package repository if available:

```bash
pip install dtools-si
```

With async support:

```bash
pip install "dtools-si[async]"
```

For editable development installs:

```bash
pip install -e dtools-si
```

## Configuration

The client requires a valid D-Tools SI API key.

Create a `.env` file in your project root:

```env
DTOOLS_API_KEY=your_api_key_here
```

Then load it in your application or tests using `python-dotenv`.

## Quick Start

```python
from dtools_si.subscribe.projects import SubscribeProjectsAPI
from dotenv import load_dotenv
from os import getenv

load_dotenv()
api_key = getenv("DTOOLS_API_KEY")

client = SubscribeProjectsAPI(api_key=api_key)
response = client.get_projects(include_archived=True)
print(response)
```

The sync clients can also be used as context managers, which reuse one HTTP connection
pool across calls and close it at the end:

```python
with SubscribeProjectsAPI(api_key=api_key) as client:
    projects = client.get_projects()
    project = client.get_project(project_id="...")
```

## Async Usage

Every subscribe API has an async counterpart in `dtools_si.aio` with the same methods
and arguments. Each method returns an awaitable.

```python
import asyncio
from dtools_si.aio import AsyncSubscribeProjectsAPI, fetch_all_pages

async def main(api_key: str) -> None:
    async with AsyncSubscribeProjectsAPI(api_key=api_key, max_concurrency=5) as client:
        # Page 1 first (to read TotalCount), then the remaining pages concurrently
        projects = await fetch_all_pages(
            client.get_projects, list_key="Projects", include_imported=True
        )

        # Fetch details concurrently; max_concurrency caps requests in flight
        details = await asyncio.gather(
            *(client.get_project(p["Id"]) for p in projects),
            return_exceptions=True,
        )

asyncio.run(main("YOUR_API_KEY"))
```

Async classes: `AsyncSubscribeProjectsAPI`, `AsyncSubscribeServiceOrdersAPI`,
`AsyncSubscribeServicePlansAPI`, `AsyncSubscribeTimeSheetsAPI`, `AsyncSubscribeTasksAPI`
(base class: `AsyncDToolsSI`).

Constructor options (in addition to `api_key` and `timeout`):

| Option | Default | Purpose |
|---|---|---|
| `max_concurrency` | `5` | Maximum requests in flight at once for this client |
| `retries` | `3` | Retries on network errors and HTTP 429/500/502/503/504 |
| `backoff` | `1.0` | Waits `backoff * 2**attempt` seconds between retries; a numeric `Retry-After` header on a 429 takes precedence |
| `client` | `None` | Your own `httpx.AsyncClient` (e.g. with a `MockTransport` for tests). It is not closed by the API class |

Other 4xx errors are raised immediately as `httpx.HTTPStatusError`. Create the client
inside the running event loop and use `async with` (or `await client.aclose()`).

## API Summary

### `DToolsSI`

Base client for the D-Tools SI API.

```python
from dtools_si import DToolsSI
client = DToolsSI(api_key="YOUR_API_KEY")
```

The client exposes internal helpers used by derived subscribe APIs:

- `_request(method, path, params)`
- `_get_resource(resource, ...)`
- `_get_resource_id(resource, id, ...)`
- `_mark_as_imported(resource, id, ...)`

### `SubscribeProjectsAPI`

Use this class to access project-related subscribe endpoints.

- `get_projects(...)`
- `get_project(project_id, co_number=None, aggregate_by=None, get_adjustments_by_item=None)`
- `get_project_comments(project_id, page_number=1, page_size=50)`
- `mark_project_as_imported(project_id, co_number=None)`

### `SubscribeServiceOrdersAPI`

Service order subscribe endpoints.

- `get_service_orders(...)`
- `get_service_order(service_order_id)`
- `get_mobile_install_site_notes(service_order_id)`
- `mark_service_order_as_imported(service_order_id)`

### `SubscribeServicePlansAPI`

Service plan subscribe endpoints.

- `get_service_plans(...)`
- `get_service_plan(service_plan_id)`
- `mark_service_plan_as_imported(service_plan_id)`

### `SubscribeTimeSheetsAPI`

Time sheet subscribe endpoints.

- `get_timesheets(...)`
- `get_timesheet(timesheet_id)`
- `mark_timesheet_as_imported(timesheet_id)`

### `SubscribeTasksAPI`

Task subscribe endpoints.

- `get_tasks(...)`
- `get_task(task_id)`
- `get_mobile_install_site_notes(task_id)`
- `get_tasks_by_project(project_id)`
- `mark_task_as_imported(task_id)`

### `utils.remove_none_values`

Utility helper that removes `None` values from request parameter dictionaries.

## Running Tests

The project includes initialization tests, offline tests for the sync and async clients
(`test_07`, `test_08`, no API key needed; `test_08` needs `httpx`), and live API
integration tests (`test_02`–`test_06`, skipped when `DTOOLS_API_KEY` is not set).

```bash
pytest
```

Integration tests use environment variables defined in `.env`:

- `DTOOLS_API_KEY`
- `DTOOLS_TEST_PROJECT_ID`
- `DTOOLS_TEST_PROJECT_CO_NUMBER`
- `DTOOLS_TEST_SERVICE_ORDER_ID`
- `DTOOLS_TEST_SERVICE_PLAN_ID`
- `DTOOLS_TEST_TIMESHEET_ID`
- `DTOOLS_TEST_TASKS_ID`

## Notes

- All request methods return a `dict` object (an empty `dict` when the API returns an empty body, e.g. `MarkAsImported`).
- The package communicates with the D-Tools SI API at `https://api.d-tools.com/SI`.
- Authentication is handled via the `X-DTSI-ApiKey` request header.
