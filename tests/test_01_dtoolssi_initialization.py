import dtools_si
from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")

def test_version():
    assert dtools_si.__version__ != "unknown"

def test_client_initialization():
    client = dtools_si.DToolsSI(DTOOLS_API_KEY)
    assert isinstance(client, dtools_si.DToolsSI)

def test_subscribe_projects_api_initialization():
    subscribe_projects = dtools_si.SubscribeProjectsAPI(DTOOLS_API_KEY)
    assert isinstance(subscribe_projects, dtools_si.SubscribeProjectsAPI)

def test_subscribe_timesheets_api_initialization():
    subscribe_timesheets = dtools_si.SubscribeTimeSheetsAPI(DTOOLS_API_KEY)
    assert isinstance(subscribe_timesheets, dtools_si.SubscribeTimeSheetsAPI)