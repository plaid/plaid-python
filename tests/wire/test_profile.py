import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_profile_get_network_status() -> None:
    """Test getNetworkStatus endpoint with WireMock"""
    test_id = "profile.get_network_status.0"
    client = get_client(test_id)
    client.profile.get_network_status(
        user={"phone_number": "phone_number"},
    )
    verify_request_count(test_id, "POST", "/profile/network_status/get", None, 1)


def test_profile_get_network_status_throws_bad_request_error() -> None:
    """Test getNetworkStatus endpoint error response (BadRequestError) with WireMock"""
    test_id = "profile.get_network_status.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.profile.get_network_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/profile/network_status/get", None, 1)


def test_profile_get_network_status_throws_unauthorized_error() -> None:
    """Test getNetworkStatus endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "profile.get_network_status.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.profile.get_network_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/profile/network_status/get", None, 1)


def test_profile_get_network_status_throws_too_many_requests_error() -> None:
    """Test getNetworkStatus endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "profile.get_network_status.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.profile.get_network_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/profile/network_status/get", None, 1)


def test_profile_get_network_status_throws_internal_server_error() -> None:
    """Test getNetworkStatus endpoint error response (InternalServerError) with WireMock"""
    test_id = "profile.get_network_status.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.profile.get_network_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/profile/network_status/get", None, 1)


def test_profile_get_network_status_throws_client_request_error() -> None:
    """Test getNetworkStatus endpoint error response (ClientRequestError) with WireMock"""
    test_id = "profile.get_network_status.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.profile.get_network_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/profile/network_status/get", None, 1)


def test_profile_get_network_status_throws_server_error() -> None:
    """Test getNetworkStatus endpoint error response (ServerError) with WireMock"""
    test_id = "profile.get_network_status.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.profile.get_network_status(
            user={"phone_number": "phone_number"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/profile/network_status/get", None, 1)
