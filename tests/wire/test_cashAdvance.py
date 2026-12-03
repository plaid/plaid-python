import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_cashAdvance_get_income_insights() -> None:
    """Test getIncomeInsights endpoint with WireMock"""
    test_id = "cash_advance.get_income_insights.0"
    client = get_client(test_id)
    client.cash_advance.get_income_insights(
        user_id="usr_9nSp2KuZ2x4JDw",
    )
    verify_request_count(test_id, "POST", "/beta/cash_advance/income_insights/v1/get", None, 1)


def test_cashAdvance_get_income_insights_throws_bad_request_error() -> None:
    """Test getIncomeInsights endpoint error response (BadRequestError) with WireMock"""
    test_id = "cash_advance.get_income_insights.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cash_advance.get_income_insights(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/cash_advance/income_insights/v1/get", None, 1)


def test_cashAdvance_get_income_insights_throws_unauthorized_error() -> None:
    """Test getIncomeInsights endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "cash_advance.get_income_insights.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cash_advance.get_income_insights(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/cash_advance/income_insights/v1/get", None, 1)


def test_cashAdvance_get_income_insights_throws_too_many_requests_error() -> None:
    """Test getIncomeInsights endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "cash_advance.get_income_insights.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cash_advance.get_income_insights(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/cash_advance/income_insights/v1/get", None, 1)


def test_cashAdvance_get_income_insights_throws_internal_server_error() -> None:
    """Test getIncomeInsights endpoint error response (InternalServerError) with WireMock"""
    test_id = "cash_advance.get_income_insights.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cash_advance.get_income_insights(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/cash_advance/income_insights/v1/get", None, 1)


def test_cashAdvance_get_income_insights_throws_client_request_error() -> None:
    """Test getIncomeInsights endpoint error response (ClientRequestError) with WireMock"""
    test_id = "cash_advance.get_income_insights.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cash_advance.get_income_insights(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/cash_advance/income_insights/v1/get", None, 1)


def test_cashAdvance_get_income_insights_throws_server_error() -> None:
    """Test getIncomeInsights endpoint error response (ServerError) with WireMock"""
    test_id = "cash_advance.get_income_insights.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cash_advance.get_income_insights(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/cash_advance/income_insights/v1/get", None, 1)
