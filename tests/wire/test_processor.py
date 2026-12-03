import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_processor_get_auth() -> None:
    """Test getAuth endpoint with WireMock"""
    test_id = "processor.get_auth.0"
    client = get_client(test_id)
    client.processor.get_auth(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/auth/get", None, 1)


def test_processor_get_auth_throws_bad_request_error() -> None:
    """Test getAuth endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_auth.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/auth/get", None, 1)


def test_processor_get_auth_throws_unauthorized_error() -> None:
    """Test getAuth endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_auth.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/auth/get", None, 1)


def test_processor_get_auth_throws_too_many_requests_error() -> None:
    """Test getAuth endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_auth.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/auth/get", None, 1)


def test_processor_get_auth_throws_internal_server_error() -> None:
    """Test getAuth endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_auth.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/auth/get", None, 1)


def test_processor_get_auth_throws_client_request_error() -> None:
    """Test getAuth endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_auth.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/auth/get", None, 1)


def test_processor_get_auth_throws_server_error() -> None:
    """Test getAuth endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_auth.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/auth/get", None, 1)


def test_processor_get_account() -> None:
    """Test getAccount endpoint with WireMock"""
    test_id = "processor.get_account.0"
    client = get_client(test_id)
    client.processor.get_account(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/account/get", None, 1)


def test_processor_get_account_throws_bad_request_error() -> None:
    """Test getAccount endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_account.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_account(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/account/get", None, 1)


def test_processor_get_account_throws_unauthorized_error() -> None:
    """Test getAccount endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_account.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_account(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/account/get", None, 1)


def test_processor_get_account_throws_too_many_requests_error() -> None:
    """Test getAccount endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_account.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_account(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/account/get", None, 1)


def test_processor_get_account_throws_internal_server_error() -> None:
    """Test getAccount endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_account.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_account(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/account/get", None, 1)


def test_processor_get_account_throws_client_request_error() -> None:
    """Test getAccount endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_account.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_account(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/account/get", None, 1)


def test_processor_get_account_throws_server_error() -> None:
    """Test getAccount endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_account.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_account(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/account/get", None, 1)


def test_processor_get_investment_holdings() -> None:
    """Test getInvestmentHoldings endpoint with WireMock"""
    test_id = "processor.get_investment_holdings.0"
    client = get_client(test_id)
    client.processor.get_investment_holdings(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/investments/holdings/get", None, 1)


def test_processor_get_investment_holdings_throws_bad_request_error() -> None:
    """Test getInvestmentHoldings endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_investment_holdings.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_holdings(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/investments/holdings/get", None, 1)


def test_processor_get_investment_holdings_throws_unauthorized_error() -> None:
    """Test getInvestmentHoldings endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_investment_holdings.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_holdings(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/investments/holdings/get", None, 1)


def test_processor_get_investment_holdings_throws_too_many_requests_error() -> None:
    """Test getInvestmentHoldings endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_investment_holdings.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_holdings(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/investments/holdings/get", None, 1)


def test_processor_get_investment_holdings_throws_internal_server_error() -> None:
    """Test getInvestmentHoldings endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_investment_holdings.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_holdings(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/investments/holdings/get", None, 1)


def test_processor_get_investment_holdings_throws_client_request_error() -> None:
    """Test getInvestmentHoldings endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_investment_holdings.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_holdings(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/investments/holdings/get", None, 1)


def test_processor_get_investment_holdings_throws_server_error() -> None:
    """Test getInvestmentHoldings endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_investment_holdings.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_holdings(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/investments/holdings/get", None, 1)


def test_processor_get_investment_auth() -> None:
    """Test getInvestmentAuth endpoint with WireMock"""
    test_id = "processor.get_investment_auth.0"
    client = get_client(test_id)
    client.processor.get_investment_auth(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/investments/auth/get", None, 1)


def test_processor_get_investment_auth_throws_bad_request_error() -> None:
    """Test getInvestmentAuth endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_investment_auth.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/investments/auth/get", None, 1)


def test_processor_get_investment_auth_throws_unauthorized_error() -> None:
    """Test getInvestmentAuth endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_investment_auth.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/investments/auth/get", None, 1)


def test_processor_get_investment_auth_throws_too_many_requests_error() -> None:
    """Test getInvestmentAuth endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_investment_auth.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/investments/auth/get", None, 1)


def test_processor_get_investment_auth_throws_internal_server_error() -> None:
    """Test getInvestmentAuth endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_investment_auth.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/investments/auth/get", None, 1)


def test_processor_get_investment_auth_throws_client_request_error() -> None:
    """Test getInvestmentAuth endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_investment_auth.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/investments/auth/get", None, 1)


def test_processor_get_investment_auth_throws_server_error() -> None:
    """Test getInvestmentAuth endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_investment_auth.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_auth(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/investments/auth/get", None, 1)


def test_processor_get_investment_transactions() -> None:
    """Test getInvestmentTransactions endpoint with WireMock"""
    test_id = "processor.get_investment_transactions.0"
    client = get_client(test_id)
    client.processor.get_investment_transactions(
        processor_token="processor_token",
        start_date=datetime.date.fromisoformat("2023-01-15"),
        end_date=datetime.date.fromisoformat("2023-01-15"),
    )
    verify_request_count(test_id, "POST", "/processor/investments/transactions/get", None, 1)


def test_processor_get_investment_transactions_throws_bad_request_error() -> None:
    """Test getInvestmentTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_investment_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/investments/transactions/get", None, 1)


def test_processor_get_investment_transactions_throws_unauthorized_error() -> None:
    """Test getInvestmentTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_investment_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/investments/transactions/get", None, 1)


def test_processor_get_investment_transactions_throws_too_many_requests_error() -> None:
    """Test getInvestmentTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_investment_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/investments/transactions/get", None, 1)


def test_processor_get_investment_transactions_throws_internal_server_error() -> None:
    """Test getInvestmentTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_investment_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/investments/transactions/get", None, 1)


def test_processor_get_investment_transactions_throws_client_request_error() -> None:
    """Test getInvestmentTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_investment_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/investments/transactions/get", None, 1)


def test_processor_get_investment_transactions_throws_server_error() -> None:
    """Test getInvestmentTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_investment_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_investment_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/investments/transactions/get", None, 1)


def test_processor_get_transactions() -> None:
    """Test getTransactions endpoint with WireMock"""
    test_id = "processor.get_transactions.0"
    client = get_client(test_id)
    client.processor.get_transactions(
        processor_token="processor_token",
        start_date=datetime.date.fromisoformat("2023-01-15"),
        end_date=datetime.date.fromisoformat("2023-01-15"),
    )
    verify_request_count(test_id, "POST", "/processor/transactions/get", None, 1)


def test_processor_get_transactions_throws_bad_request_error() -> None:
    """Test getTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/transactions/get", None, 1)


def test_processor_get_transactions_throws_unauthorized_error() -> None:
    """Test getTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/transactions/get", None, 1)


def test_processor_get_transactions_throws_too_many_requests_error() -> None:
    """Test getTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/transactions/get", None, 1)


def test_processor_get_transactions_throws_internal_server_error() -> None:
    """Test getTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/transactions/get", None, 1)


def test_processor_get_transactions_throws_client_request_error() -> None:
    """Test getTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/transactions/get", None, 1)


def test_processor_get_transactions_throws_server_error() -> None:
    """Test getTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_transactions(
            processor_token="processor_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/transactions/get", None, 1)


def test_processor_sync_transactions() -> None:
    """Test syncTransactions endpoint with WireMock"""
    test_id = "processor.sync_transactions.0"
    client = get_client(test_id)
    client.processor.sync_transactions(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/transactions/sync", None, 1)


def test_processor_sync_transactions_throws_bad_request_error() -> None:
    """Test syncTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.sync_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.sync_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/transactions/sync", None, 1)


def test_processor_sync_transactions_throws_unauthorized_error() -> None:
    """Test syncTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.sync_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.sync_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/transactions/sync", None, 1)


def test_processor_sync_transactions_throws_too_many_requests_error() -> None:
    """Test syncTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.sync_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.sync_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/transactions/sync", None, 1)


def test_processor_sync_transactions_throws_internal_server_error() -> None:
    """Test syncTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.sync_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.sync_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/transactions/sync", None, 1)


def test_processor_sync_transactions_throws_client_request_error() -> None:
    """Test syncTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.sync_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.sync_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/transactions/sync", None, 1)


def test_processor_sync_transactions_throws_server_error() -> None:
    """Test syncTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "processor.sync_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.sync_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/transactions/sync", None, 1)


def test_processor_refresh_transactions() -> None:
    """Test refreshTransactions endpoint with WireMock"""
    test_id = "processor.refresh_transactions.0"
    client = get_client(test_id)
    client.processor.refresh_transactions(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/transactions/refresh", None, 1)


def test_processor_refresh_transactions_throws_bad_request_error() -> None:
    """Test refreshTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.refresh_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.refresh_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/transactions/refresh", None, 1)


def test_processor_refresh_transactions_throws_unauthorized_error() -> None:
    """Test refreshTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.refresh_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.refresh_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/transactions/refresh", None, 1)


def test_processor_refresh_transactions_throws_too_many_requests_error() -> None:
    """Test refreshTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.refresh_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.refresh_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/transactions/refresh", None, 1)


def test_processor_refresh_transactions_throws_internal_server_error() -> None:
    """Test refreshTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.refresh_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.refresh_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/transactions/refresh", None, 1)


def test_processor_refresh_transactions_throws_client_request_error() -> None:
    """Test refreshTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.refresh_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.refresh_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/transactions/refresh", None, 1)


def test_processor_refresh_transactions_throws_server_error() -> None:
    """Test refreshTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "processor.refresh_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.refresh_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/transactions/refresh", None, 1)


def test_processor_get_recurring_transactions() -> None:
    """Test getRecurringTransactions endpoint with WireMock"""
    test_id = "processor.get_recurring_transactions.0"
    client = get_client(test_id)
    client.processor.get_recurring_transactions(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/transactions/recurring/get", None, 1)


def test_processor_get_recurring_transactions_throws_bad_request_error() -> None:
    """Test getRecurringTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_recurring_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_recurring_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/transactions/recurring/get", None, 1)


def test_processor_get_recurring_transactions_throws_unauthorized_error() -> None:
    """Test getRecurringTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_recurring_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_recurring_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/transactions/recurring/get", None, 1)


def test_processor_get_recurring_transactions_throws_too_many_requests_error() -> None:
    """Test getRecurringTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_recurring_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_recurring_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/transactions/recurring/get", None, 1)


def test_processor_get_recurring_transactions_throws_internal_server_error() -> None:
    """Test getRecurringTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_recurring_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_recurring_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/transactions/recurring/get", None, 1)


def test_processor_get_recurring_transactions_throws_client_request_error() -> None:
    """Test getRecurringTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_recurring_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_recurring_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/transactions/recurring/get", None, 1)


def test_processor_get_recurring_transactions_throws_server_error() -> None:
    """Test getRecurringTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_recurring_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_recurring_transactions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/transactions/recurring/get", None, 1)


def test_processor_create_bank_transfer() -> None:
    """Test createBankTransfer endpoint with WireMock"""
    test_id = "processor.create_bank_transfer.0"
    client = get_client(test_id)
    client.processor.create_bank_transfer(
        idempotency_key="idempotency_key",
        processor_token="processor_token",
        type="debit",
        network="ach",
        amount="amount",
        iso_currency_code="iso_currency_code",
        description="description",
        user={"legal_name": "legal_name"},
    )
    verify_request_count(test_id, "POST", "/processor/bank_transfer/create", None, 1)


def test_processor_create_bank_transfer_throws_bad_request_error() -> None:
    """Test createBankTransfer endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.create_bank_transfer.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_bank_transfer(
            idempotency_key="idempotency_key",
            processor_token="processor_token",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/bank_transfer/create", None, 1)


def test_processor_create_bank_transfer_throws_unauthorized_error() -> None:
    """Test createBankTransfer endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.create_bank_transfer.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_bank_transfer(
            idempotency_key="idempotency_key",
            processor_token="processor_token",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/bank_transfer/create", None, 1)


def test_processor_create_bank_transfer_throws_too_many_requests_error() -> None:
    """Test createBankTransfer endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.create_bank_transfer.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_bank_transfer(
            idempotency_key="idempotency_key",
            processor_token="processor_token",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/bank_transfer/create", None, 1)


def test_processor_create_bank_transfer_throws_internal_server_error() -> None:
    """Test createBankTransfer endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.create_bank_transfer.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_bank_transfer(
            idempotency_key="idempotency_key",
            processor_token="processor_token",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/bank_transfer/create", None, 1)


def test_processor_create_bank_transfer_throws_client_request_error() -> None:
    """Test createBankTransfer endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.create_bank_transfer.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_bank_transfer(
            idempotency_key="idempotency_key",
            processor_token="processor_token",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/bank_transfer/create", None, 1)


def test_processor_create_bank_transfer_throws_server_error() -> None:
    """Test createBankTransfer endpoint error response (ServerError) with WireMock"""
    test_id = "processor.create_bank_transfer.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_bank_transfer(
            idempotency_key="idempotency_key",
            processor_token="processor_token",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/bank_transfer/create", None, 1)


def test_processor_get_liabilities() -> None:
    """Test getLiabilities endpoint with WireMock"""
    test_id = "processor.get_liabilities.0"
    client = get_client(test_id)
    client.processor.get_liabilities(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/liabilities/get", None, 1)


def test_processor_get_liabilities_throws_bad_request_error() -> None:
    """Test getLiabilities endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_liabilities.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_liabilities(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/liabilities/get", None, 1)


def test_processor_get_liabilities_throws_unauthorized_error() -> None:
    """Test getLiabilities endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_liabilities.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_liabilities(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/liabilities/get", None, 1)


def test_processor_get_liabilities_throws_too_many_requests_error() -> None:
    """Test getLiabilities endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_liabilities.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_liabilities(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/liabilities/get", None, 1)


def test_processor_get_liabilities_throws_internal_server_error() -> None:
    """Test getLiabilities endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_liabilities.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_liabilities(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/liabilities/get", None, 1)


def test_processor_get_liabilities_throws_client_request_error() -> None:
    """Test getLiabilities endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_liabilities.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_liabilities(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/liabilities/get", None, 1)


def test_processor_get_liabilities_throws_server_error() -> None:
    """Test getLiabilities endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_liabilities.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_liabilities(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/liabilities/get", None, 1)


def test_processor_get_identity() -> None:
    """Test getIdentity endpoint with WireMock"""
    test_id = "processor.get_identity.0"
    client = get_client(test_id)
    client.processor.get_identity(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/identity/get", None, 1)


def test_processor_get_identity_throws_bad_request_error() -> None:
    """Test getIdentity endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_identity.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/identity/get", None, 1)


def test_processor_get_identity_throws_unauthorized_error() -> None:
    """Test getIdentity endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_identity.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/identity/get", None, 1)


def test_processor_get_identity_throws_too_many_requests_error() -> None:
    """Test getIdentity endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_identity.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/identity/get", None, 1)


def test_processor_get_identity_throws_internal_server_error() -> None:
    """Test getIdentity endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_identity.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/identity/get", None, 1)


def test_processor_get_identity_throws_client_request_error() -> None:
    """Test getIdentity endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_identity.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/identity/get", None, 1)


def test_processor_get_identity_throws_server_error() -> None:
    """Test getIdentity endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_identity.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/identity/get", None, 1)


def test_processor_match_identity() -> None:
    """Test matchIdentity endpoint with WireMock"""
    test_id = "processor.match_identity.0"
    client = get_client(test_id)
    client.processor.match_identity(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/identity/match", None, 1)


def test_processor_match_identity_throws_bad_request_error() -> None:
    """Test matchIdentity endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.match_identity.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.match_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/identity/match", None, 1)


def test_processor_match_identity_throws_unauthorized_error() -> None:
    """Test matchIdentity endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.match_identity.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.match_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/identity/match", None, 1)


def test_processor_match_identity_throws_too_many_requests_error() -> None:
    """Test matchIdentity endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.match_identity.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.match_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/identity/match", None, 1)


def test_processor_match_identity_throws_internal_server_error() -> None:
    """Test matchIdentity endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.match_identity.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.match_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/identity/match", None, 1)


def test_processor_match_identity_throws_client_request_error() -> None:
    """Test matchIdentity endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.match_identity.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.match_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/identity/match", None, 1)


def test_processor_match_identity_throws_server_error() -> None:
    """Test matchIdentity endpoint error response (ServerError) with WireMock"""
    test_id = "processor.match_identity.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.match_identity(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/identity/match", None, 1)


def test_processor_get_balance() -> None:
    """Test getBalance endpoint with WireMock"""
    test_id = "processor.get_balance.0"
    client = get_client(test_id)
    client.processor.get_balance(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/balance/get", None, 1)


def test_processor_get_balance_throws_bad_request_error() -> None:
    """Test getBalance endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_balance.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_balance(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/balance/get", None, 1)


def test_processor_get_balance_throws_unauthorized_error() -> None:
    """Test getBalance endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_balance.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_balance(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/balance/get", None, 1)


def test_processor_get_balance_throws_too_many_requests_error() -> None:
    """Test getBalance endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_balance.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_balance(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/balance/get", None, 1)


def test_processor_get_balance_throws_internal_server_error() -> None:
    """Test getBalance endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_balance.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_balance(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/balance/get", None, 1)


def test_processor_get_balance_throws_client_request_error() -> None:
    """Test getBalance endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_balance.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_balance(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/balance/get", None, 1)


def test_processor_get_balance_throws_server_error() -> None:
    """Test getBalance endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_balance.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_balance(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/balance/get", None, 1)


def test_processor_create_token() -> None:
    """Test createToken endpoint with WireMock"""
    test_id = "processor.create_token.0"
    client = get_client(test_id)
    client.processor.create_token(
        access_token="access_token",
        account_id="account_id",
        processor="dwolla",
    )
    verify_request_count(test_id, "POST", "/processor/token/create", None, 1)


def test_processor_create_token_throws_bad_request_error() -> None:
    """Test createToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.create_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_token(
            access_token="access_token",
            account_id="account_id",
            processor="dwolla",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/token/create", None, 1)


def test_processor_create_token_throws_unauthorized_error() -> None:
    """Test createToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.create_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_token(
            access_token="access_token",
            account_id="account_id",
            processor="dwolla",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/token/create", None, 1)


def test_processor_create_token_throws_too_many_requests_error() -> None:
    """Test createToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.create_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_token(
            access_token="access_token",
            account_id="account_id",
            processor="dwolla",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/token/create", None, 1)


def test_processor_create_token_throws_internal_server_error() -> None:
    """Test createToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.create_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_token(
            access_token="access_token",
            account_id="account_id",
            processor="dwolla",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/token/create", None, 1)


def test_processor_create_token_throws_client_request_error() -> None:
    """Test createToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.create_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_token(
            access_token="access_token",
            account_id="account_id",
            processor="dwolla",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/token/create", None, 1)


def test_processor_create_token_throws_server_error() -> None:
    """Test createToken endpoint error response (ServerError) with WireMock"""
    test_id = "processor.create_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_token(
            access_token="access_token",
            account_id="account_id",
            processor="dwolla",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/token/create", None, 1)


def test_processor_set_token_permissions() -> None:
    """Test setTokenPermissions endpoint with WireMock"""
    test_id = "processor.set_token_permissions.0"
    client = get_client(test_id)
    client.processor.set_token_permissions(
        processor_token="processor_token",
        products=["assets"],
    )
    verify_request_count(test_id, "POST", "/processor/token/permissions/set", None, 1)


def test_processor_set_token_permissions_throws_bad_request_error() -> None:
    """Test setTokenPermissions endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.set_token_permissions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.set_token_permissions(
            processor_token="processor_token",
            products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/token/permissions/set", None, 1)


def test_processor_set_token_permissions_throws_unauthorized_error() -> None:
    """Test setTokenPermissions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.set_token_permissions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.set_token_permissions(
            processor_token="processor_token",
            products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/token/permissions/set", None, 1)


def test_processor_set_token_permissions_throws_too_many_requests_error() -> None:
    """Test setTokenPermissions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.set_token_permissions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.set_token_permissions(
            processor_token="processor_token",
            products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/token/permissions/set", None, 1)


def test_processor_set_token_permissions_throws_internal_server_error() -> None:
    """Test setTokenPermissions endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.set_token_permissions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.set_token_permissions(
            processor_token="processor_token",
            products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/token/permissions/set", None, 1)


def test_processor_set_token_permissions_throws_client_request_error() -> None:
    """Test setTokenPermissions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.set_token_permissions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.set_token_permissions(
            processor_token="processor_token",
            products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/token/permissions/set", None, 1)


def test_processor_set_token_permissions_throws_server_error() -> None:
    """Test setTokenPermissions endpoint error response (ServerError) with WireMock"""
    test_id = "processor.set_token_permissions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.set_token_permissions(
            processor_token="processor_token",
            products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/token/permissions/set", None, 1)


def test_processor_get_token_permissions() -> None:
    """Test getTokenPermissions endpoint with WireMock"""
    test_id = "processor.get_token_permissions.0"
    client = get_client(test_id)
    client.processor.get_token_permissions(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/token/permissions/get", None, 1)


def test_processor_get_token_permissions_throws_bad_request_error() -> None:
    """Test getTokenPermissions endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.get_token_permissions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_token_permissions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/token/permissions/get", None, 1)


def test_processor_get_token_permissions_throws_unauthorized_error() -> None:
    """Test getTokenPermissions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.get_token_permissions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_token_permissions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/token/permissions/get", None, 1)


def test_processor_get_token_permissions_throws_too_many_requests_error() -> None:
    """Test getTokenPermissions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.get_token_permissions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_token_permissions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/token/permissions/get", None, 1)


def test_processor_get_token_permissions_throws_internal_server_error() -> None:
    """Test getTokenPermissions endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.get_token_permissions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_token_permissions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/token/permissions/get", None, 1)


def test_processor_get_token_permissions_throws_client_request_error() -> None:
    """Test getTokenPermissions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.get_token_permissions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_token_permissions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/token/permissions/get", None, 1)


def test_processor_get_token_permissions_throws_server_error() -> None:
    """Test getTokenPermissions endpoint error response (ServerError) with WireMock"""
    test_id = "processor.get_token_permissions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.get_token_permissions(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/token/permissions/get", None, 1)


def test_processor_update_token_webhook() -> None:
    """Test updateTokenWebhook endpoint with WireMock"""
    test_id = "processor.update_token_webhook.0"
    client = get_client(test_id)
    client.processor.update_token_webhook(
        processor_token="processor_token",
        webhook=None,
    )
    verify_request_count(test_id, "POST", "/processor/token/webhook/update", None, 1)


def test_processor_update_token_webhook_throws_bad_request_error() -> None:
    """Test updateTokenWebhook endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.update_token_webhook.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.update_token_webhook(
            processor_token="processor_token",
            webhook=None,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/token/webhook/update", None, 1)


def test_processor_update_token_webhook_throws_unauthorized_error() -> None:
    """Test updateTokenWebhook endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.update_token_webhook.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.update_token_webhook(
            processor_token="processor_token",
            webhook=None,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/token/webhook/update", None, 1)


def test_processor_update_token_webhook_throws_too_many_requests_error() -> None:
    """Test updateTokenWebhook endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.update_token_webhook.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.update_token_webhook(
            processor_token="processor_token",
            webhook=None,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/token/webhook/update", None, 1)


def test_processor_update_token_webhook_throws_internal_server_error() -> None:
    """Test updateTokenWebhook endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.update_token_webhook.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.update_token_webhook(
            processor_token="processor_token",
            webhook=None,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/token/webhook/update", None, 1)


def test_processor_update_token_webhook_throws_client_request_error() -> None:
    """Test updateTokenWebhook endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.update_token_webhook.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.update_token_webhook(
            processor_token="processor_token",
            webhook=None,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/token/webhook/update", None, 1)


def test_processor_update_token_webhook_throws_server_error() -> None:
    """Test updateTokenWebhook endpoint error response (ServerError) with WireMock"""
    test_id = "processor.update_token_webhook.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.update_token_webhook(
            processor_token="processor_token",
            webhook=None,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/token/webhook/update", None, 1)


def test_processor_create_stripe_bank_account_token() -> None:
    """Test createStripeBankAccountToken endpoint with WireMock"""
    test_id = "processor.create_stripe_bank_account_token.0"
    client = get_client(test_id)
    client.processor.create_stripe_bank_account_token(
        access_token="access_token",
        account_id="account_id",
    )
    verify_request_count(test_id, "POST", "/processor/stripe/bank_account_token/create", None, 1)


def test_processor_create_stripe_bank_account_token_throws_bad_request_error() -> None:
    """Test createStripeBankAccountToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.create_stripe_bank_account_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_stripe_bank_account_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/stripe/bank_account_token/create", None, 1)


def test_processor_create_stripe_bank_account_token_throws_unauthorized_error() -> None:
    """Test createStripeBankAccountToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.create_stripe_bank_account_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_stripe_bank_account_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/stripe/bank_account_token/create", None, 1)


def test_processor_create_stripe_bank_account_token_throws_too_many_requests_error() -> None:
    """Test createStripeBankAccountToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.create_stripe_bank_account_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_stripe_bank_account_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/stripe/bank_account_token/create", None, 1)


def test_processor_create_stripe_bank_account_token_throws_internal_server_error() -> None:
    """Test createStripeBankAccountToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.create_stripe_bank_account_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_stripe_bank_account_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/stripe/bank_account_token/create", None, 1)


def test_processor_create_stripe_bank_account_token_throws_client_request_error() -> None:
    """Test createStripeBankAccountToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.create_stripe_bank_account_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_stripe_bank_account_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/stripe/bank_account_token/create", None, 1)


def test_processor_create_stripe_bank_account_token_throws_server_error() -> None:
    """Test createStripeBankAccountToken endpoint error response (ServerError) with WireMock"""
    test_id = "processor.create_stripe_bank_account_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_stripe_bank_account_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/stripe/bank_account_token/create", None, 1)


def test_processor_create_apex_processor_token() -> None:
    """Test createApexProcessorToken endpoint with WireMock"""
    test_id = "processor.create_apex_processor_token.0"
    client = get_client(test_id)
    client.processor.create_apex_processor_token(
        access_token="access_token",
        account_id="account_id",
    )
    verify_request_count(test_id, "POST", "/processor/apex/processor_token/create", None, 1)


def test_processor_create_apex_processor_token_throws_bad_request_error() -> None:
    """Test createApexProcessorToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.create_apex_processor_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_apex_processor_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/apex/processor_token/create", None, 1)


def test_processor_create_apex_processor_token_throws_unauthorized_error() -> None:
    """Test createApexProcessorToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.create_apex_processor_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_apex_processor_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/apex/processor_token/create", None, 1)


def test_processor_create_apex_processor_token_throws_too_many_requests_error() -> None:
    """Test createApexProcessorToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.create_apex_processor_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_apex_processor_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/apex/processor_token/create", None, 1)


def test_processor_create_apex_processor_token_throws_internal_server_error() -> None:
    """Test createApexProcessorToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.create_apex_processor_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_apex_processor_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/apex/processor_token/create", None, 1)


def test_processor_create_apex_processor_token_throws_client_request_error() -> None:
    """Test createApexProcessorToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.create_apex_processor_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_apex_processor_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/apex/processor_token/create", None, 1)


def test_processor_create_apex_processor_token_throws_server_error() -> None:
    """Test createApexProcessorToken endpoint error response (ServerError) with WireMock"""
    test_id = "processor.create_apex_processor_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.create_apex_processor_token(
            access_token="access_token",
            account_id="account_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/apex/processor_token/create", None, 1)
