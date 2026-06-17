import dtoolssi
from dtoolssi.subscribe.tasks import SubscribeTasksAPI

import pandas as pd
from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
DTOOLS_TEST_TASKS_ID = getenv("DTOOLS_TEST_TASKS_ID")

def test_get_service_orders():
    client = SubscribeTasksAPI(api_key=DTOOLS_API_KEY)
    response = client.get_tasks()
    assert response.status_code == 200
    assert response.json() is not None

def test_get_service_order():
    client = SubscribeTasksAPI(api_key=DTOOLS_API_KEY)
    response = client.get_task(task_id=DTOOLS_TEST_TASKS_ID)
    assert response.status_code == 200
    assert response.json() is not None
