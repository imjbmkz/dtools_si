import dtoolssi
from dtoolssi.subscribe.projects import SubscribeProjectsAPI

import pandas as pd
from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
DTOOLS_TEST_PROJECT_ID = getenv("DTOOLS_TEST_PROJECT_ID")
DTOOLS_TEST_PROJECT_CO_NUMBER = getenv("DTOOLS_TEST_PROJECT_CO_NUMBER")

def test_version():
    assert dtoolssi.__version__ != "unknown"

def test_get_projects():
    client = SubscribeProjectsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_projects(include_archived=True)
    assert response.status_code == 200
    assert response.json() is not None

# def test_get_projects_as_frame():
#     client = SubscribeProjectsAPI(api_key=DTOOLS_API_KEY)
#     df = client.get_projects(include_archived=True, as_frame=True)
#     print(df.head())
#     assert isinstance(df, pd.DataFrame)
#     assert not df.empty

def test_get_project():
    client = SubscribeProjectsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_project(project_id=DTOOLS_TEST_PROJECT_ID)
    assert response.status_code == 200
    assert response.json() is not None

def test_get_project_with_co():
    client = SubscribeProjectsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_project(project_id=DTOOLS_TEST_PROJECT_ID, co_number=DTOOLS_TEST_PROJECT_CO_NUMBER)
    assert response.status_code == 200
    assert response.json() is not None

