import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_bankTransfer_event_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "bank_transfer.event.list_.0"
    client = get_client(test_id)
    client.bank_transfer.event.list()
    verify_request_count(test_id, "POST", "/bank_transfer/event/list", None, 1)


def test_bankTransfer_event_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "bank_transfer.event.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/event/list", None, 1)


def test_bankTransfer_event_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "bank_transfer.event.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.list()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/bank_transfer/event/list", None, 1)


def test_bankTransfer_event_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "bank_transfer.event.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.list()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/bank_transfer/event/list", None, 1)


def test_bankTransfer_event_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "bank_transfer.event.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/event/list", None, 1)


def test_bankTransfer_event_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "bank_transfer.event.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/event/list", None, 1)


def test_bankTransfer_event_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "bank_transfer.event.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/event/list", None, 1)


def test_bankTransfer_event_sync() -> None:
    """Test sync endpoint with WireMock"""
    test_id = "bank_transfer.event.sync.0"
    client = get_client(test_id)
    client.bank_transfer.event.sync(
        after_id=1,
    )
    verify_request_count(test_id, "POST", "/bank_transfer/event/sync", None, 1)


def test_bankTransfer_event_sync_throws_bad_request_error() -> None:
    """Test sync endpoint error response (BadRequestError) with WireMock"""
    test_id = "bank_transfer.event.sync.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.sync(
            after_id=1,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/event/sync", None, 1)


def test_bankTransfer_event_sync_throws_unauthorized_error() -> None:
    """Test sync endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "bank_transfer.event.sync.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.sync(
            after_id=1,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/bank_transfer/event/sync", None, 1)


def test_bankTransfer_event_sync_throws_too_many_requests_error() -> None:
    """Test sync endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "bank_transfer.event.sync.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.sync(
            after_id=1,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/bank_transfer/event/sync", None, 1)


def test_bankTransfer_event_sync_throws_internal_server_error() -> None:
    """Test sync endpoint error response (InternalServerError) with WireMock"""
    test_id = "bank_transfer.event.sync.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.sync(
            after_id=1,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/event/sync", None, 1)


def test_bankTransfer_event_sync_throws_client_request_error() -> None:
    """Test sync endpoint error response (ClientRequestError) with WireMock"""
    test_id = "bank_transfer.event.sync.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.sync(
            after_id=1,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/event/sync", None, 1)


def test_bankTransfer_event_sync_throws_server_error() -> None:
    """Test sync endpoint error response (ServerError) with WireMock"""
    test_id = "bank_transfer.event.sync.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.event.sync(
            after_id=1,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/event/sync", None, 1)
