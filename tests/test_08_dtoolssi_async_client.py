"""Offline tests for the async client, using httpx.MockTransport (no API key needed).

Tests drive coroutines with asyncio.run, so pytest-asyncio isn't required.
"""
import asyncio
import json
import subprocess
import sys

import pytest

httpx = pytest.importorskip("httpx")

import dtools_si.aio.client as aio_client  # noqa: E402
from dtools_si.aio import (  # noqa: E402
    AsyncDToolsSI,
    AsyncSubscribeProjectsAPI,
    AsyncSubscribeServiceOrdersAPI,
    AsyncSubscribeServicePlansAPI,
    AsyncSubscribeTasksAPI,
    AsyncSubscribeTimeSheetsAPI,
    fetch_all_pages,
)
from dtools_si.subscribe.projects import SubscribeProjectsAPI  # noqa: E402

BASE = "https://api.d-tools.com/SI"


def make(cls, handler, **kwargs):
    """Build an async client whose requests go to `handler` instead of the network."""
    kwargs.setdefault("backoff", 0)
    http = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    return cls(api_key="test-key", client=http, **kwargs), http


def json_response(payload, status_code=200, headers=None):
    return httpx.Response(status_code, content=json.dumps(payload).encode(), headers=headers)


# ------------------------------------------------------------------ structure

def test_async_classes_reuse_sync_endpoints():
    for cls in (AsyncSubscribeProjectsAPI, AsyncSubscribeServiceOrdersAPI,
                AsyncSubscribeServicePlansAPI, AsyncSubscribeTasksAPI,
                AsyncSubscribeTimeSheetsAPI):
        assert cls.__mro__[1] is AsyncDToolsSI
        assert cls._request is AsyncDToolsSI._request
    assert AsyncSubscribeProjectsAPI.get_projects is SubscribeProjectsAPI.get_projects


def test_sync_package_does_not_import_httpx():
    code = "import sys, dtools_si; assert 'httpx' not in sys.modules"
    subprocess.run([sys.executable, "-c", code], check=True)


def test_sync_context_manager_is_blocked():
    client, _ = make(AsyncSubscribeProjectsAPI, lambda r: json_response({}))
    with pytest.raises(TypeError):
        with client:
            pass


def test_invalid_max_concurrency():
    with pytest.raises(ValueError):
        AsyncSubscribeProjectsAPI(api_key="k", max_concurrency=0)


# ------------------------------------------------------------------ requests

def test_list_request_url_params_and_headers():
    seen = []

    def handler(request):
        seen.append(request)
        return json_response({"Projects": [{"Id": "p1"}], "TotalCount": 1})

    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI, handler)
        result = await client.get_projects(include_imported=True, clients=["A", "B"],
                                           page_size=10)
        return result

    result = asyncio.run(main())
    assert result == {"Projects": [{"Id": "p1"}], "TotalCount": 1}
    req = seen[0]
    assert req.method == "GET"
    assert str(req.url).startswith(f"{BASE}/Subscribe/Projects?")
    assert req.url.params["clients[0]"] == "A"
    assert req.url.params["clients[1]"] == "B"
    assert req.url.params["includeImported"] == "true"
    assert req.url.params["pageSize"] == "10"
    assert "searchText" not in req.url.params  # None values are dropped
    assert req.headers["X-DTSI-ApiKey"] == "test-key"


def test_mark_as_imported_put_with_empty_body():
    seen = []

    def handler(request):
        seen.append(request)
        return httpx.Response(200, content=b"")

    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI, handler)
        return await client.mark_project_as_imported("p1", co_number=2)

    assert asyncio.run(main()) == {}
    assert seen[0].method == "PUT"
    assert seen[0].url.path == "/SI/Subscribe/Projects/MarkAsImported"
    assert seen[0].url.params["id"] == "p1"
    assert seen[0].url.params["coNumber"] == "2"


# ------------------------------------------------------------------ retries

def test_retries_on_5xx_then_succeeds():
    calls = []

    def handler(request):
        calls.append(request)
        return json_response({}, 503) if len(calls) < 3 else json_response({"Id": "p1"})

    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI, handler, retries=3)
        return await client.get_project("p1")

    assert asyncio.run(main()) == {"Id": "p1"}
    assert len(calls) == 3


def test_retries_on_transport_error():
    calls = []

    def handler(request):
        calls.append(request)
        if len(calls) == 1:
            raise httpx.ConnectError("boom", request=request)
        return json_response({"ok": True})

    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI, handler)
        return await client.get_project("p1")

    assert asyncio.run(main()) == {"ok": True}
    assert len(calls) == 2


def test_gives_up_after_retries():
    calls = []

    def handler(request):
        calls.append(request)
        return json_response({}, 500)

    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI, handler, retries=2)
        await client.get_project("p1")

    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(main())
    assert len(calls) == 3  # 1 try + 2 retries


def test_no_retry_on_client_error():
    calls = []

    def handler(request):
        calls.append(request)
        return json_response({"Message": "not found"}, 404)

    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI, handler, retries=3)
        await client.get_project("missing")

    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(main())
    assert len(calls) == 1


def test_retry_after_header_and_backoff(monkeypatch):
    sleeps = []

    async def fake_sleep(seconds):
        sleeps.append(seconds)

    monkeypatch.setattr(aio_client.asyncio, "sleep", fake_sleep)
    responses = iter([
        json_response({}, 429, headers={"Retry-After": "7"}),
        json_response({}, 502),
        json_response({"ok": True}),
    ])

    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI, lambda r: next(responses),
                         retries=3, backoff=0.5)
        return await client.get_project("p1")

    assert asyncio.run(main()) == {"ok": True}
    assert sleeps == [7.0, 1.0]  # Retry-After, then backoff * 2**1


# ------------------------------------------------------------------ concurrency

def test_max_concurrency_is_respected():
    in_flight = 0
    peak = 0

    async def handler(request):
        nonlocal in_flight, peak
        in_flight += 1
        peak = max(peak, in_flight)
        await asyncio.sleep(0.02)
        in_flight -= 1
        return json_response({"Id": request.url.params["id"]})

    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI, handler, max_concurrency=2)
        return await asyncio.gather(*(client.get_project(f"p{i}") for i in range(6)))

    results = asyncio.run(main())
    assert [r["Id"] for r in results] == [f"p{i}" for i in range(6)]
    assert peak == 2


# ------------------------------------------------------------------ client lifecycle

def test_owned_client_is_closed():
    async def main():
        async with AsyncSubscribeProjectsAPI(api_key="k") as client:
            http = client._client
        return http.is_closed

    assert asyncio.run(main()) is True


def test_injected_client_is_not_closed():
    async def main():
        client, http = make(AsyncSubscribeProjectsAPI, lambda r: json_response({}))
        async with client:
            pass
        closed = http.is_closed
        await http.aclose()
        return closed

    assert asyncio.run(main()) is False


# ------------------------------------------------------------------ paging

ITEMS = [{"Id": f"p{i}"} for i in range(7)]


def paged_handler(include_total=True):
    def handler(request):
        page = int(request.url.params["pageNumber"])
        size = int(request.url.params["pageSize"])
        body = {"Projects": ITEMS[(page - 1) * size: page * size]}
        if include_total:
            body["TotalCount"] = len(ITEMS)
        return json_response(body)
    return handler


@pytest.mark.parametrize("include_total", [True, False])
def test_fetch_all_pages(include_total):
    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI, paged_handler(include_total))
        return await fetch_all_pages(client.get_projects, list_key="Projects",
                                     page_size=3, include_imported=True)

    assert asyncio.run(main()) == ITEMS


def test_fetch_all_pages_empty():
    async def main():
        client, _ = make(AsyncSubscribeProjectsAPI,
                         lambda r: json_response({"Projects": [], "TotalCount": 0}))
        return await fetch_all_pages(client.get_projects, list_key="Projects")

    assert asyncio.run(main()) == []
