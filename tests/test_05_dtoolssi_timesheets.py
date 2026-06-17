import dtoolssi
from dtoolssi.subscribe.timesheets import SubscribeTimeSheetsAPI

import pandas as pd
from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
DTOOLS_TEST_TIMESHEET_ID = getenv("DTOOLS_TEST_TIMESHEET_ID")

def test_get_service_orders():
    client = SubscribeTimeSheetsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_timesheets()
    assert response.status_code == 200
    assert response.json() is not None

def test_get_service_order():
    client = SubscribeTimeSheetsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_timesheet(timesheet_id=DTOOLS_TEST_TIMESHEET_ID)
    assert response.status_code == 200
    assert response.json() is not None
