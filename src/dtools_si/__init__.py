from importlib.metadata import PackageNotFoundError, version

# single source versioning from the installed package (stored in pyproject.toml)
try:
    __version__ = version("dtools-si")
except PackageNotFoundError:
    __version__ = "unknown"

from dtools_si.client import DToolsSI
from dtools_si.subscribe.projects import SubscribeProjectsAPI
from dtools_si.subscribe.timesheets import SubscribeTimeSheetsAPI
from dtools_si.subscribe.tasks import SubscribeTasksAPI
from dtools_si.subscribe.service_orders import SubscribeServiceOrdersAPI
from dtools_si.subscribe.service_plans import SubscribeServicePlansAPI
from dtools_si.utils import remove_none_values

__all__ = [
    "__version__",
    "DToolsSI",
    "SubscribeProjectsAPI",
    "SubscribeTimeSheetsAPI",
    "SubscribeTasksAPI",
    "SubscribeServiceOrdersAPI",
    "SubscribeServicePlansAPI",
]