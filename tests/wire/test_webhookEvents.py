import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_webhookEvents_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "webhook_events.list_.0"
    client = get_client(test_id)
    client.webhook_events.list(
        count=100,
    )
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)


def test_webhookEvents_list__filtered() -> None:
    """Test list endpoint (filtered example) with WireMock"""
    test_id = "webhook_events.list_.1"
    client = get_client(test_id)
    client.webhook_events.list(
        count=100,
        webhook_types=["ITEM", "AUTH"],
        delivery_statuses=["FAILED"],
    )
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)


def test_webhookEvents_list__cursor_continuation() -> None:
    """Test list endpoint (cursor-continuation example) with WireMock"""
    test_id = "webhook_events.list_.2"
    client = get_client(test_id)
    client.webhook_events.list(
        cursor="eyJzZW50X3RpbWUiOiIyMDI2LTA3LTIxVDE0OjMyOjAwWiIsIndlYmhvb2tfbWVzc2FnZV9pZCI6IndobXNnXzR0UTlwTnpMMnZCeFlLIn0",
    )
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)


def test_webhookEvents_list__pending_last_page() -> None:
    """Test list endpoint (pending-last-page example) with WireMock"""
    test_id = "webhook_events.list_.3"
    client = get_client(test_id)
    client.webhook_events.list(
        count=100,
    )
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)


def test_webhookEvents_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "webhook_events.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook_events.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)


def test_webhookEvents_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "webhook_events.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook_events.list()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)


def test_webhookEvents_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "webhook_events.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook_events.list()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)


def test_webhookEvents_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "webhook_events.list_.7"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook_events.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)


def test_webhookEvents_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "webhook_events.list_.8"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook_events.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)


def test_webhookEvents_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "webhook_events.list_.9"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook_events.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/webhook_events/list", None, 1)
