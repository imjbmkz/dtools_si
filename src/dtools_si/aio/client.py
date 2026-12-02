# dtools_si/aio/client.py
from __future__ import annotations

import asyncio
from typing import Any, Dict, Optional

try:
    import httpx
except ImportError as exc:  # pragma: no cover - only hit when the extra is missing
    raise ImportError(
        "Async support requires httpx. Install it with: pip install 'dtools-si[async]'"
    ) from exc

from dtools_si.client import DToolsSI
from dtools_si.utils import parse_json_body

RETRYABLE_STATUS_CODES = frozenset({429, 500, 502, 503, 504})


class AsyncDToolsSI(DToolsSI):
    """
    Async base client for the D-Tools SI API.

    Only the transport differs from DToolsSI: `_request` is a coroutine, so every
    endpoint method inherited from the sync resource classes returns an awaitable.

    Use it as an async context manager so the connection pool is closed:

        async with AsyncSubscribeProjectsAPI(api_key) as client:
            projects = await client.get_projects()

    Create the client inside the running event loop and don't share it across loops.
    """

    def __init__(
        self,
        api_key: str,
        timeout: int = 60,
        max_concurrency: int = 5,
        retries: int = 3,
        backoff: float = 1.0,
        client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        """
        Args:
            api_key: D-Tools SI API key.
            timeout: Request timeout in seconds.
            max_concurrency: Maximum requests in flight at once for this client.
            retries: Retries for network errors and HTTP 429/5xx responses.
            backoff: Base delay in seconds; waits backoff * 2**attempt between retries.
                A Retry-After header (in seconds) on a 429 response takes precedence.
            client: Optional pre-configured httpx.AsyncClient (e.g. with a MockTransport
                for tests). A client passed in is not closed by this class.
        """
        super().__init__(api_key, timeout)
        if max_concurrency < 1:
            raise ValueError("max_concurrency must be at least 1")
        self.max_concurrency = max_concurrency
        self.retries = retries
        self.backoff = backoff
        self._owns_client = client is None
        self._client = client or httpx.AsyncClient(timeout=timeout)
        self._semaphore = asyncio.Semaphore(max_concurrency)

    async def aclose(self) -> None:
        """ Close the underlying HTTP client (only if this instance created it). """
        if self._owns_client:
            await self._client.aclose()

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc_info) -> None:
        await self.aclose()

    # The sync context manager would leave the async client open, so block it.
    def __enter__(self):
        raise TypeError("Use 'async with' for async clients.")

    def close(self) -> None:
        raise TypeError("Use 'await client.aclose()' for async clients.")

    async def _request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> dict:
        """ Async version of DToolsSI._request with concurrency limit and retries. """
        url = f"{self.BASE_URL}{path}"
        attempt = 0
        while True:
            wait: Optional[float] = None
            try:
                async with self._semaphore:
                    response = await self._client.request(
                        method, url, params=params, headers=self.headers
                    )
                response.raise_for_status()
                return parse_json_body(response.content)
            except httpx.HTTPStatusError as exc:
                status = exc.response.status_code
                if status not in RETRYABLE_STATUS_CODES or attempt >= self.retries:
                    raise
                wait = _retry_after_seconds(exc.response)
            except httpx.TransportError:
                if attempt >= self.retries:
                    raise
            await asyncio.sleep(wait if wait is not None else self.backoff * 2 ** attempt)
            attempt += 1


def _retry_after_seconds(response: httpx.Response) -> Optional[float]:
    """ Seconds from a numeric Retry-After header, if present. """
    value = response.headers.get("Retry-After")
    try:
        return max(float(value), 0.0) if value is not None else None
    except ValueError:
        return None  # HTTP-date form isn't supported; fall back to backoff
