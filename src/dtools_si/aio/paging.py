# dtools_si/aio/paging.py
from __future__ import annotations

import asyncio
import math
from typing import Any, Awaitable, Callable


async def fetch_all_pages(
    method: Callable[..., Awaitable[dict]],
    *,
    list_key: str,
    page_size: int = 50,
    total_key: str = "TotalCount",
    **filters: Any,
) -> list[dict]:
    """
    Fetch every page of a list endpoint and return the combined items.

    Page 1 is fetched first to read the total count; the remaining pages are then
    fetched concurrently (bounded by the client's max_concurrency).

    Example:
        projects = await fetch_all_pages(
            client.get_projects, list_key="Projects", include_imported=True
        )

    Args:
        method: A bound async list method, e.g. client.get_projects.
        list_key: Response field holding the items, e.g. "Projects".
        page_size: Items per page.
        total_key: Response field holding the total item count.
        **filters: Other keyword arguments passed to `method` on every page.

    If the response has no total count, pages are fetched one after another until a
    short or empty page is returned.
    """
    if page_size < 1:
        raise ValueError("page_size must be at least 1")

    first = await method(page_number=1, page_size=page_size, **filters)
    items = list(first.get(list_key) or [])
    total = first.get(total_key)

    if total is None:
        # No total count: walk the pages sequentially.
        page, last_count = 1, len(items)
        while last_count == page_size:
            page += 1
            response = await method(page_number=page, page_size=page_size, **filters)
            page_items = response.get(list_key) or []
            items.extend(page_items)
            last_count = len(page_items)
        return items

    pages = math.ceil(int(total) / page_size)
    rest = await asyncio.gather(*(
        method(page_number=p, page_size=page_size, **filters) for p in range(2, pages + 1)
    ))
    for response in rest:
        items.extend(response.get(list_key) or [])
    return items
