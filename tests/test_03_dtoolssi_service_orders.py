import pytest

import dtools_si
from dtools_si.subscribe.service_orders import SubscribeServiceOrdersAPI

from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
DTOOLS_TEST_SERVICE_ORDER_ID = getenv("DTOOLS_TEST_SERVICE_ORDER_ID")

pytestmark = pytest.mark.skipif(not DTOOLS_API_KEY, reason="DTOOLS_API_KEY not set")

def test_get_service_orders():
    client = SubscribeServiceOrdersAPI(api_key=DTOOLS_API_KEY)
    response = client.get_service_orders()
    assert isinstance(response, dict)

def test_get_service_order():
    client = SubscribeServiceOrdersAPI(api_key=DTOOLS_API_KEY)
    response = client.get_service_order(service_order_id=DTOOLS_TEST_SERVICE_ORDER_ID)
    assert isinstance(response, dict)
