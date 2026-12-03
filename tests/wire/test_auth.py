import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_auth_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "auth.get.0"
    client = get_client(test_id)
    client.auth.get(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/auth/get", None, 1)


def test_auth_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "auth.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/auth/get", None, 1)


def test_auth_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "auth.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/auth/get", None, 1)


def test_auth_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "auth.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/auth/get", None, 1)


def test_auth_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "auth.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/auth/get", None, 1)


def test_auth_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "auth.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/auth/get", None, 1)


def test_auth_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "auth.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/auth/get", None, 1)


def test_auth_verify() -> None:
    """Test verify endpoint with WireMock"""
    test_id = "auth.verify.0"
    client = get_client(test_id)
    client.auth.verify(
        numbers={"ach": {"account": "account", "routing": "routing"}},
    )
    verify_request_count(test_id, "POST", "/auth/verify", None, 1)


def test_auth_verify_throws_bad_request_error() -> None:
    """Test verify endpoint error response (BadRequestError) with WireMock"""
    test_id = "auth.verify.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.verify(
            numbers={"ach": {"account": "account", "routing": "routing"}},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/auth/verify", None, 1)


def test_auth_verify_throws_unauthorized_error() -> None:
    """Test verify endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "auth.verify.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.verify(
            numbers={"ach": {"account": "account", "routing": "routing"}},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/auth/verify", None, 1)


def test_auth_verify_throws_too_many_requests_error() -> None:
    """Test verify endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "auth.verify.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.verify(
            numbers={"ach": {"account": "account", "routing": "routing"}},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/auth/verify", None, 1)


def test_auth_verify_throws_internal_server_error() -> None:
    """Test verify endpoint error response (InternalServerError) with WireMock"""
    test_id = "auth.verify.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.verify(
            numbers={"ach": {"account": "account", "routing": "routing"}},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/auth/verify", None, 1)


def test_auth_verify_throws_client_request_error() -> None:
    """Test verify endpoint error response (ClientRequestError) with WireMock"""
    test_id = "auth.verify.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.verify(
            numbers={"ach": {"account": "account", "routing": "routing"}},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/auth/verify", None, 1)


def test_auth_verify_throws_server_error() -> None:
    """Test verify endpoint error response (ServerError) with WireMock"""
    test_id = "auth.verify.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.auth.verify(
            numbers={"ach": {"account": "account", "routing": "routing"}},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/auth/verify", None, 1)
