import dtoolssi
from dtoolssi.subscribe.service_orders import SubscribeServiceOrdersAPI

import pandas as pd
from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
DTOOLS_TEST_SERVICE_ORDER_ID = getenv("DTOOLS_TEST_SERVICE_ORDER_ID")

def test_get_service_orders():
    client = SubscribeServiceOrdersAPI(api_key=DTOOLS_API_KEY)
    response = client.get_service_orders()
    assert response.status_code == 200
    assert response.json() is not None

def test_get_service_order():
    client = SubscribeServiceOrdersAPI(api_key=DTOOLS_API_KEY)
    response = client.get_service_order(service_order_id=DTOOLS_TEST_SERVICE_ORDER_ID)
    assert response.status_code == 200
    assert response.json() is not None
