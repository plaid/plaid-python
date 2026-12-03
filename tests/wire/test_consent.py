import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_consent_get_events() -> None:
    """Test getEvents endpoint with WireMock"""
    test_id = "consent.get_events.0"
    client = get_client(test_id)
    client.consent.get_events(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/consent/events/get", None, 1)


def test_consent_get_events_throws_bad_request_error() -> None:
    """Test getEvents endpoint error response (BadRequestError) with WireMock"""
    test_id = "consent.get_events.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.consent.get_events(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/consent/events/get", None, 1)


def test_consent_get_events_throws_unauthorized_error() -> None:
    """Test getEvents endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "consent.get_events.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.consent.get_events(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/consent/events/get", None, 1)


def test_consent_get_events_throws_too_many_requests_error() -> None:
    """Test getEvents endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "consent.get_events.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.consent.get_events(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/consent/events/get", None, 1)


def test_consent_get_events_throws_internal_server_error() -> None:
    """Test getEvents endpoint error response (InternalServerError) with WireMock"""
    test_id = "consent.get_events.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.consent.get_events(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/consent/events/get", None, 1)


def test_consent_get_events_throws_client_request_error() -> None:
    """Test getEvents endpoint error response (ClientRequestError) with WireMock"""
    test_id = "consent.get_events.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.consent.get_events(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/consent/events/get", None, 1)


def test_consent_get_events_throws_server_error() -> None:
    """Test getEvents endpoint error response (ServerError) with WireMock"""
    test_id = "consent.get_events.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.consent.get_events(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/consent/events/get", None, 1)
