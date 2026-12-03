import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_user_account_get_session() -> None:
    """Test getSession endpoint with WireMock"""
    test_id = "user.account.get_session.0"
    client = get_client(test_id)
    client.user.account.get_session(
        public_token="public_token",
    )
    verify_request_count(test_id, "POST", "/user_account/session/get", None, 1)


def test_user_account_get_session_throws_bad_request_error() -> None:
    """Test getSession endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.account.get_session.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.get_session(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user_account/session/get", None, 1)


def test_user_account_get_session_throws_unauthorized_error() -> None:
    """Test getSession endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.account.get_session.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.get_session(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user_account/session/get", None, 1)


def test_user_account_get_session_throws_too_many_requests_error() -> None:
    """Test getSession endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.account.get_session.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.get_session(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user_account/session/get", None, 1)


def test_user_account_get_session_throws_internal_server_error() -> None:
    """Test getSession endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.account.get_session.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.get_session(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user_account/session/get", None, 1)


def test_user_account_get_session_throws_client_request_error() -> None:
    """Test getSession endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.account.get_session.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.get_session(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user_account/session/get", None, 1)


def test_user_account_get_session_throws_server_error() -> None:
    """Test getSession endpoint error response (ServerError) with WireMock"""
    test_id = "user.account.get_session.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.get_session(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user_account/session/get", None, 1)


def test_user_account_send_session_event() -> None:
    """Test sendSessionEvent endpoint with WireMock"""
    test_id = "user.account.send_session_event.0"
    client = get_client(test_id)
    client.user.account.send_session_event(
        link_session_id="link_session_id",
        event={"name": "name", "timestamp": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")},
    )
    verify_request_count(test_id, "POST", "/user_account/session/event/send", None, 1)


def test_user_account_send_session_event_throws_bad_request_error() -> None:
    """Test sendSessionEvent endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.account.send_session_event.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.send_session_event(
            link_session_id="link_session_id",
            event={"name": "name", "timestamp": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user_account/session/event/send", None, 1)


def test_user_account_send_session_event_throws_unauthorized_error() -> None:
    """Test sendSessionEvent endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.account.send_session_event.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.send_session_event(
            link_session_id="link_session_id",
            event={"name": "name", "timestamp": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user_account/session/event/send", None, 1)


def test_user_account_send_session_event_throws_too_many_requests_error() -> None:
    """Test sendSessionEvent endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.account.send_session_event.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.send_session_event(
            link_session_id="link_session_id",
            event={"name": "name", "timestamp": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user_account/session/event/send", None, 1)


def test_user_account_send_session_event_throws_internal_server_error() -> None:
    """Test sendSessionEvent endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.account.send_session_event.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.send_session_event(
            link_session_id="link_session_id",
            event={"name": "name", "timestamp": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user_account/session/event/send", None, 1)


def test_user_account_send_session_event_throws_client_request_error() -> None:
    """Test sendSessionEvent endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.account.send_session_event.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.send_session_event(
            link_session_id="link_session_id",
            event={"name": "name", "timestamp": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user_account/session/event/send", None, 1)


def test_user_account_send_session_event_throws_server_error() -> None:
    """Test sendSessionEvent endpoint error response (ServerError) with WireMock"""
    test_id = "user.account.send_session_event.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.account.send_session_event(
            link_session_id="link_session_id",
            event={"name": "name", "timestamp": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00")},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user_account/session/event/send", None, 1)
