import pytest

import dtools_si
from dtools_si.subscribe.projects import SubscribeProjectsAPI

from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
DTOOLS_TEST_PROJECT_ID = getenv("DTOOLS_TEST_PROJECT_ID")
DTOOLS_TEST_PROJECT_CO_NUMBER = getenv("DTOOLS_TEST_PROJECT_CO_NUMBER")

pytestmark = pytest.mark.skipif(not DTOOLS_API_KEY, reason="DTOOLS_API_KEY not set")

def test_get_projects():
    client = SubscribeProjectsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_projects(include_archived=True)
    assert isinstance(response, dict)

def test_get_project():
    client = SubscribeProjectsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_project(project_id=DTOOLS_TEST_PROJECT_ID)
    assert isinstance(response, dict)

def test_get_project_with_co():
    client = SubscribeProjectsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_project(project_id=DTOOLS_TEST_PROJECT_ID, co_number=DTOOLS_TEST_PROJECT_CO_NUMBER)
    assert isinstance(response, dict)

