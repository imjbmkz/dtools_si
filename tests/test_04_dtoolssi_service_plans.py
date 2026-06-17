import dtoolssi
from dtoolssi.subscribe.service_plans import SubscribeServicePlansAPI

import pandas as pd
from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
DTOOLS_TEST_SERVICE_PLAN_ID = getenv("DTOOLS_TEST_SERVICE_PLAN_ID")

def test_get_service_orders():
    client = SubscribeServicePlansAPI(api_key=DTOOLS_API_KEY)
    response = client.get_service_plans()
    assert response.status_code == 200
    assert response.json() is not None

def test_get_service_order():
    client = SubscribeServicePlansAPI(api_key=DTOOLS_API_KEY)
    response = client.get_service_plan(service_plan_id=DTOOLS_TEST_SERVICE_PLAN_ID)
    assert response.status_code == 200
    assert response.json() is not None
