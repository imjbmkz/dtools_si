import dtoolssi
from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")

def test_version():
    assert dtoolssi.__version__ != "unknown"

def test_client_initialization():
    client = dtoolssi.DToolsSI(DTOOLS_API_KEY)
    assert isinstance(client, dtoolssi.DToolsSI)

def test_subscribe_projects_api_initialization():
    subscribe_projects = dtoolssi.SubscribeProjectsAPI(DTOOLS_API_KEY)
    assert isinstance(subscribe_projects, dtoolssi.SubscribeProjectsAPI)

def test_subscribe_timesheets_api_initialization():
    subscribe_timesheets = dtoolssi.SubscribeTimeSheetsAPI(DTOOLS_API_KEY)
    assert isinstance(subscribe_timesheets, dtoolssi.SubscribeTimeSheetsAPI)