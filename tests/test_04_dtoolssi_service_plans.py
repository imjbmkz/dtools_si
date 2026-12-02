import pytest

import dtools_si
from dtools_si.subscribe.service_plans import SubscribeServicePlansAPI

from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
DTOOLS_TEST_SERVICE_PLAN_ID = getenv("DTOOLS_TEST_SERVICE_PLAN_ID")

pytestmark = pytest.mark.skipif(not DTOOLS_API_KEY, reason="DTOOLS_API_KEY not set")

def test_get_service_orders():
    client = SubscribeServicePlansAPI(api_key=DTOOLS_API_KEY)
    response = client.get_service_plans()
    assert isinstance(response, dict)

def test_get_service_order():
    client = SubscribeServicePlansAPI(api_key=DTOOLS_API_KEY)
    response = client.get_service_plan(service_plan_id=DTOOLS_TEST_SERVICE_PLAN_ID)
    assert isinstance(response, dict)
