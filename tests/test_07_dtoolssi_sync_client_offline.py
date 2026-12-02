"""Offline tests for the sync client (no API key or network needed)."""
import pytest

from dtools_si import SubscribeProjectsAPI, SubscribeTasksAPI


class FakeResponse:
    def __init__(self, content: bytes = b"", status_code: int = 200):
        self.content = content
        self.status_code = status_code

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")


class FakeSession:
    def __init__(self, response: FakeResponse):
        self.response = response
        self.calls = []
        self.closed = False

    def request(self, **kwargs):
        self.calls.append(kwargs)
        return self.response

    def close(self):
        self.closed = True


def make_client(cls, response):
    client = cls(api_key="test-key")
    client._session = FakeSession(response)
    return client


def test_json_body_is_parsed():
    client = make_client(SubscribeProjectsAPI, FakeResponse(b'{"Projects": [], "TotalCount": 0}'))
    assert client.get_projects() == {"Projects": [], "TotalCount": 0}


@pytest.mark.parametrize("body", [b"", b"   ", b"\r\n"])
def test_empty_body_returns_empty_dict(body):
    client = make_client(SubscribeTasksAPI, FakeResponse(body))
    assert client.mark_task_as_imported("task-1") == {}
    call = client._session.calls[0]
    assert call["method"] == "PUT"
    assert call["url"] == "https://api.d-tools.com/SI/Subscribe/Task/MarkAsImported"
    assert call["params"] == {"id": "task-1"}


def test_session_is_reused_and_closed():
    client = SubscribeProjectsAPI(api_key="test-key")
    session = client.session
    assert client.session is session
    assert session.headers["X-DTSI-ApiKey"] == "test-key"
    client.close()
    assert client._session is None


def test_context_manager_closes_session():
    with SubscribeProjectsAPI(api_key="test-key") as client:
        fake = FakeSession(FakeResponse(b"{}"))
        client._session = fake
        client.get_project("p1")
    assert fake.closed
