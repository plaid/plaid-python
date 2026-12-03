import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_cashflowReport_refresh() -> None:
    """Test refresh endpoint with WireMock"""
    test_id = "cashflow_report.refresh.0"
    client = get_client(test_id)
    client.cashflow_report.refresh(
        access_token="access_token",
        days_requested=1,
    )
    verify_request_count(test_id, "POST", "/cashflow_report/refresh", None, 1)


def test_cashflowReport_refresh_throws_bad_request_error() -> None:
    """Test refresh endpoint error response (BadRequestError) with WireMock"""
    test_id = "cashflow_report.refresh.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.refresh(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cashflow_report/refresh", None, 1)


def test_cashflowReport_refresh_throws_unauthorized_error() -> None:
    """Test refresh endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "cashflow_report.refresh.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.refresh(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cashflow_report/refresh", None, 1)


def test_cashflowReport_refresh_throws_too_many_requests_error() -> None:
    """Test refresh endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "cashflow_report.refresh.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.refresh(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cashflow_report/refresh", None, 1)


def test_cashflowReport_refresh_throws_internal_server_error() -> None:
    """Test refresh endpoint error response (InternalServerError) with WireMock"""
    test_id = "cashflow_report.refresh.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.refresh(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cashflow_report/refresh", None, 1)


def test_cashflowReport_refresh_throws_client_request_error() -> None:
    """Test refresh endpoint error response (ClientRequestError) with WireMock"""
    test_id = "cashflow_report.refresh.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.refresh(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cashflow_report/refresh", None, 1)


def test_cashflowReport_refresh_throws_server_error() -> None:
    """Test refresh endpoint error response (ServerError) with WireMock"""
    test_id = "cashflow_report.refresh.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.refresh(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cashflow_report/refresh", None, 1)


def test_cashflowReport_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "cashflow_report.get.0"
    client = get_client(test_id)
    client.cashflow_report.get(
        access_token="access_token",
        days_requested=1,
    )
    verify_request_count(test_id, "POST", "/cashflow_report/get", None, 1)


def test_cashflowReport_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "cashflow_report.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cashflow_report/get", None, 1)


def test_cashflowReport_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "cashflow_report.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cashflow_report/get", None, 1)


def test_cashflowReport_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "cashflow_report.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cashflow_report/get", None, 1)


def test_cashflowReport_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "cashflow_report.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cashflow_report/get", None, 1)


def test_cashflowReport_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "cashflow_report.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cashflow_report/get", None, 1)


def test_cashflowReport_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "cashflow_report.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get(
            access_token="access_token",
            days_requested=730,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cashflow_report/get", None, 1)


def test_cashflowReport_get_transactions() -> None:
    """Test getTransactions endpoint with WireMock"""
    test_id = "cashflow_report.get_transactions.0"
    client = get_client(test_id)
    client.cashflow_report.get_transactions(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/cashflow_report/transactions/get", None, 1)


def test_cashflowReport_get_transactions_throws_bad_request_error() -> None:
    """Test getTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "cashflow_report.get_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_transactions(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cashflow_report/transactions/get", None, 1)


def test_cashflowReport_get_transactions_throws_unauthorized_error() -> None:
    """Test getTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "cashflow_report.get_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_transactions(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cashflow_report/transactions/get", None, 1)


def test_cashflowReport_get_transactions_throws_too_many_requests_error() -> None:
    """Test getTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "cashflow_report.get_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_transactions(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cashflow_report/transactions/get", None, 1)


def test_cashflowReport_get_transactions_throws_internal_server_error() -> None:
    """Test getTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "cashflow_report.get_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_transactions(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cashflow_report/transactions/get", None, 1)


def test_cashflowReport_get_transactions_throws_client_request_error() -> None:
    """Test getTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "cashflow_report.get_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_transactions(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cashflow_report/transactions/get", None, 1)


def test_cashflowReport_get_transactions_throws_server_error() -> None:
    """Test getTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "cashflow_report.get_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_transactions(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cashflow_report/transactions/get", None, 1)


def test_cashflowReport_get_insights() -> None:
    """Test getInsights endpoint with WireMock"""
    test_id = "cashflow_report.get_insights.0"
    client = get_client(test_id)
    client.cashflow_report.get_insights(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/cashflow_report/insights/get", None, 1)


def test_cashflowReport_get_insights_throws_bad_request_error() -> None:
    """Test getInsights endpoint error response (BadRequestError) with WireMock"""
    test_id = "cashflow_report.get_insights.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_insights(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cashflow_report/insights/get", None, 1)


def test_cashflowReport_get_insights_throws_unauthorized_error() -> None:
    """Test getInsights endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "cashflow_report.get_insights.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_insights(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cashflow_report/insights/get", None, 1)


def test_cashflowReport_get_insights_throws_too_many_requests_error() -> None:
    """Test getInsights endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "cashflow_report.get_insights.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_insights(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cashflow_report/insights/get", None, 1)


def test_cashflowReport_get_insights_throws_internal_server_error() -> None:
    """Test getInsights endpoint error response (InternalServerError) with WireMock"""
    test_id = "cashflow_report.get_insights.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_insights(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cashflow_report/insights/get", None, 1)


def test_cashflowReport_get_insights_throws_client_request_error() -> None:
    """Test getInsights endpoint error response (ClientRequestError) with WireMock"""
    test_id = "cashflow_report.get_insights.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_insights(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cashflow_report/insights/get", None, 1)


def test_cashflowReport_get_insights_throws_server_error() -> None:
    """Test getInsights endpoint error response (ServerError) with WireMock"""
    test_id = "cashflow_report.get_insights.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cashflow_report.get_insights(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cashflow_report/insights/get", None, 1)
