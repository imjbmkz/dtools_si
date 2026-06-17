from importlib.metadata import PackageNotFoundError, version

# single source versioning from the installed package (stored in pyproject.toml)
try:
    __version__ = version("dtoolssi")
except PackageNotFoundError:
    __version__ = "unknown"

from dtoolssi.client import DToolsSI
from dtoolssi.subscribe.projects import SubscribeProjectsAPI
from dtoolssi.subscribe.timesheets import SubscribeTimeSheetsAPI
from dtoolssi.subscribe.tasks import SubscribeTasksAPI
from dtoolssi.subscribe.service_orders import SubscribeServiceOrdersAPI
from dtoolssi.subscribe.service_plans import SubscribeServicePlansAPI
from dtoolssi.utils import remove_none_values

__all__ = [
    "__version__",
    "DToolsSI",
    "SubscribeProjectsAPI",
    "SubscribeTimeSheetsAPI",
    "SubscribeTasksAPI",
    "SubscribeServiceOrdersAPI",
    "SubscribeServicePlansAPI",
]