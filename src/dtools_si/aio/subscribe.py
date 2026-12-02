# dtools_si/aio/subscribe.py
"""
Async versions of the subscribe APIs.

Each class combines AsyncDToolsSI (async transport) with the matching sync resource
class (endpoints). AsyncDToolsSI comes first in the MRO, so its async `_request` is
used and every endpoint method returns an awaitable with the same arguments as the
sync version. Endpoint logic lives only in dtools_si.subscribe.*.
"""
from dtools_si.aio.client import AsyncDToolsSI
from dtools_si.subscribe.projects import SubscribeProjectsAPI
from dtools_si.subscribe.service_orders import SubscribeServiceOrdersAPI
from dtools_si.subscribe.service_plans import SubscribeServicePlansAPI
from dtools_si.subscribe.tasks import SubscribeTasksAPI
from dtools_si.subscribe.timesheets import SubscribeTimeSheetsAPI


class AsyncSubscribeProjectsAPI(AsyncDToolsSI, SubscribeProjectsAPI):
    """ Async SubscribeProjectsAPI. All endpoint methods must be awaited. """


class AsyncSubscribeServiceOrdersAPI(AsyncDToolsSI, SubscribeServiceOrdersAPI):
    """ Async SubscribeServiceOrdersAPI. All endpoint methods must be awaited. """


class AsyncSubscribeServicePlansAPI(AsyncDToolsSI, SubscribeServicePlansAPI):
    """ Async SubscribeServicePlansAPI. All endpoint methods must be awaited. """


class AsyncSubscribeTasksAPI(AsyncDToolsSI, SubscribeTasksAPI):
    """ Async SubscribeTasksAPI. All endpoint methods must be awaited. """


class AsyncSubscribeTimeSheetsAPI(AsyncDToolsSI, SubscribeTimeSheetsAPI):
    """ Async SubscribeTimeSheetsAPI. All endpoint methods must be awaited. """
