import pytest

import dtools_si
from dtools_si.subscribe.timesheets import SubscribeTimeSheetsAPI

from os import getenv
from dotenv import load_dotenv

load_dotenv()
DTOOLS_API_KEY = getenv("DTOOLS_API_KEY")
DTOOLS_TEST_TIMESHEET_ID = getenv("DTOOLS_TEST_TIMESHEET_ID")

pytestmark = pytest.mark.skipif(not DTOOLS_API_KEY, reason="DTOOLS_API_KEY not set")

def test_get_service_orders():
    client = SubscribeTimeSheetsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_timesheets()
    assert isinstance(response, dict)

def test_get_service_order():
    client = SubscribeTimeSheetsAPI(api_key=DTOOLS_API_KEY)
    response = client.get_timesheet(timesheet_id=DTOOLS_TEST_TIMESHEET_ID)
    assert isinstance(response, dict)
