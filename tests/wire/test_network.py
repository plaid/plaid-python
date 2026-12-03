import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_network_get_status() -> None:
    """Test getStatus endpoint with WireMock"""
    test_id = "network.get_status.0"
    client = get_client(test_id)
    client.network.get_status(
        user={"phone_number": "phone_number"},
    )
    verify_request_count(test_id, "POST", "/network/status/get", None, 1)


def test_network_get_status_throws_bad_request_error() -> None:
    """Test getStatus endpoint error response (BadRequestError) with WireMock"""
    test_id = "network.get_status.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.network.get_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/network/status/get", None, 1)


def test_network_get_status_throws_unauthorized_error() -> None:
    """Test getStatus endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "network.get_status.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.network.get_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/network/status/get", None, 1)


def test_network_get_status_throws_too_many_requests_error() -> None:
    """Test getStatus endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "network.get_status.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.network.get_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/network/status/get", None, 1)


def test_network_get_status_throws_internal_server_error() -> None:
    """Test getStatus endpoint error response (InternalServerError) with WireMock"""
    test_id = "network.get_status.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.network.get_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/network/status/get", None, 1)


def test_network_get_status_throws_client_request_error() -> None:
    """Test getStatus endpoint error response (ClientRequestError) with WireMock"""
    test_id = "network.get_status.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.network.get_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/network/status/get", None, 1)


def test_network_get_status_throws_server_error() -> None:
    """Test getStatus endpoint error response (ServerError) with WireMock"""
    test_id = "network.get_status.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.network.get_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/network/status/get", None, 1)
