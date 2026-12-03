import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_accounts_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "accounts.get.0"
    client = get_client(test_id)
    client.accounts.get(
        access_token="string",
        options={"account_ids": ["string"]},
    )
    verify_request_count(test_id, "POST", "/accounts/get", None, 1)


def test_accounts_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "accounts.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/accounts/get", None, 1)


def test_accounts_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "accounts.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/accounts/get", None, 1)


def test_accounts_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "accounts.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/accounts/get", None, 1)


def test_accounts_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "accounts.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/accounts/get", None, 1)


def test_accounts_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "accounts.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/accounts/get", None, 1)


def test_accounts_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "accounts.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/accounts/get", None, 1)


def test_accounts_get_balance() -> None:
    """Test getBalance endpoint with WireMock"""
    test_id = "accounts.get_balance.0"
    client = get_client(test_id)
    client.accounts.get_balance(
        access_token="string",
        options={"account_ids": ["string"]},
    )
    verify_request_count(test_id, "POST", "/accounts/balance/get", None, 1)


def test_accounts_get_balance_throws_bad_request_error() -> None:
    """Test getBalance endpoint error response (BadRequestError) with WireMock"""
    test_id = "accounts.get_balance.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get_balance(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/accounts/balance/get", None, 1)


def test_accounts_get_balance_throws_unauthorized_error() -> None:
    """Test getBalance endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "accounts.get_balance.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get_balance(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/accounts/balance/get", None, 1)


def test_accounts_get_balance_throws_too_many_requests_error() -> None:
    """Test getBalance endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "accounts.get_balance.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get_balance(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/accounts/balance/get", None, 1)


def test_accounts_get_balance_throws_internal_server_error() -> None:
    """Test getBalance endpoint error response (InternalServerError) with WireMock"""
    test_id = "accounts.get_balance.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get_balance(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/accounts/balance/get", None, 1)


def test_accounts_get_balance_throws_client_request_error() -> None:
    """Test getBalance endpoint error response (ClientRequestError) with WireMock"""
    test_id = "accounts.get_balance.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get_balance(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/accounts/balance/get", None, 1)


def test_accounts_get_balance_throws_server_error() -> None:
    """Test getBalance endpoint error response (ServerError) with WireMock"""
    test_id = "accounts.get_balance.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.accounts.get_balance(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/accounts/balance/get", None, 1)
