import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_investments_get_holdings() -> None:
    """Test getHoldings endpoint with WireMock"""
    test_id = "investments.get_holdings.0"
    client = get_client(test_id)
    client.investments.get_holdings(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/investments/holdings/get", None, 1)


def test_investments_get_holdings_throws_bad_request_error() -> None:
    """Test getHoldings endpoint error response (BadRequestError) with WireMock"""
    test_id = "investments.get_holdings.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_holdings(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/investments/holdings/get", None, 1)


def test_investments_get_holdings_throws_unauthorized_error() -> None:
    """Test getHoldings endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "investments.get_holdings.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_holdings(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/investments/holdings/get", None, 1)


def test_investments_get_holdings_throws_too_many_requests_error() -> None:
    """Test getHoldings endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "investments.get_holdings.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_holdings(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/investments/holdings/get", None, 1)


def test_investments_get_holdings_throws_internal_server_error() -> None:
    """Test getHoldings endpoint error response (InternalServerError) with WireMock"""
    test_id = "investments.get_holdings.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_holdings(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/investments/holdings/get", None, 1)


def test_investments_get_holdings_throws_client_request_error() -> None:
    """Test getHoldings endpoint error response (ClientRequestError) with WireMock"""
    test_id = "investments.get_holdings.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_holdings(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/investments/holdings/get", None, 1)


def test_investments_get_holdings_throws_server_error() -> None:
    """Test getHoldings endpoint error response (ServerError) with WireMock"""
    test_id = "investments.get_holdings.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_holdings(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/investments/holdings/get", None, 1)


def test_investments_get_transactions() -> None:
    """Test getTransactions endpoint with WireMock"""
    test_id = "investments.get_transactions.0"
    client = get_client(test_id)
    client.investments.get_transactions(
        access_token="access_token",
        start_date=datetime.date.fromisoformat("2023-01-15"),
        end_date=datetime.date.fromisoformat("2023-01-15"),
    )
    verify_request_count(test_id, "POST", "/investments/transactions/get", None, 1)


def test_investments_get_transactions_throws_bad_request_error() -> None:
    """Test getTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "investments.get_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_transactions(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/investments/transactions/get", None, 1)


def test_investments_get_transactions_throws_unauthorized_error() -> None:
    """Test getTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "investments.get_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_transactions(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/investments/transactions/get", None, 1)


def test_investments_get_transactions_throws_too_many_requests_error() -> None:
    """Test getTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "investments.get_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_transactions(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/investments/transactions/get", None, 1)


def test_investments_get_transactions_throws_internal_server_error() -> None:
    """Test getTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "investments.get_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_transactions(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/investments/transactions/get", None, 1)


def test_investments_get_transactions_throws_client_request_error() -> None:
    """Test getTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "investments.get_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_transactions(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/investments/transactions/get", None, 1)


def test_investments_get_transactions_throws_server_error() -> None:
    """Test getTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "investments.get_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_transactions(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/investments/transactions/get", None, 1)


def test_investments_refresh() -> None:
    """Test refresh endpoint with WireMock"""
    test_id = "investments.refresh.0"
    client = get_client(test_id)
    client.investments.refresh(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/investments/refresh", None, 1)


def test_investments_refresh_throws_bad_request_error() -> None:
    """Test refresh endpoint error response (BadRequestError) with WireMock"""
    test_id = "investments.refresh.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/investments/refresh", None, 1)


def test_investments_refresh_throws_unauthorized_error() -> None:
    """Test refresh endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "investments.refresh.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/investments/refresh", None, 1)


def test_investments_refresh_throws_too_many_requests_error() -> None:
    """Test refresh endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "investments.refresh.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/investments/refresh", None, 1)


def test_investments_refresh_throws_internal_server_error() -> None:
    """Test refresh endpoint error response (InternalServerError) with WireMock"""
    test_id = "investments.refresh.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/investments/refresh", None, 1)


def test_investments_refresh_throws_client_request_error() -> None:
    """Test refresh endpoint error response (ClientRequestError) with WireMock"""
    test_id = "investments.refresh.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/investments/refresh", None, 1)


def test_investments_refresh_throws_server_error() -> None:
    """Test refresh endpoint error response (ServerError) with WireMock"""
    test_id = "investments.refresh.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/investments/refresh", None, 1)


def test_investments_get_auth() -> None:
    """Test getAuth endpoint with WireMock"""
    test_id = "investments.get_auth.0"
    client = get_client(test_id)
    client.investments.get_auth(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/investments/auth/get", None, 1)


def test_investments_get_auth_throws_bad_request_error() -> None:
    """Test getAuth endpoint error response (BadRequestError) with WireMock"""
    test_id = "investments.get_auth.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_auth(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/investments/auth/get", None, 1)


def test_investments_get_auth_throws_unauthorized_error() -> None:
    """Test getAuth endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "investments.get_auth.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_auth(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/investments/auth/get", None, 1)


def test_investments_get_auth_throws_too_many_requests_error() -> None:
    """Test getAuth endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "investments.get_auth.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_auth(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/investments/auth/get", None, 1)


def test_investments_get_auth_throws_internal_server_error() -> None:
    """Test getAuth endpoint error response (InternalServerError) with WireMock"""
    test_id = "investments.get_auth.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_auth(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/investments/auth/get", None, 1)


def test_investments_get_auth_throws_client_request_error() -> None:
    """Test getAuth endpoint error response (ClientRequestError) with WireMock"""
    test_id = "investments.get_auth.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_auth(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/investments/auth/get", None, 1)


def test_investments_get_auth_throws_server_error() -> None:
    """Test getAuth endpoint error response (ServerError) with WireMock"""
    test_id = "investments.get_auth.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.investments.get_auth(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/investments/auth/get", None, 1)
