import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_monitoringInsights_subscribe() -> None:
    """Test subscribe endpoint with WireMock"""
    test_id = "monitoring_insights.subscribe.0"
    client = get_client(test_id)
    client.monitoring_insights.subscribe(
        webhook="webhook",
    )
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/subscribe", None, 1)


def test_monitoringInsights_subscribe_throws_bad_request_error() -> None:
    """Test subscribe endpoint error response (BadRequestError) with WireMock"""
    test_id = "monitoring_insights.subscribe.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.subscribe(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/subscribe", None, 1)


def test_monitoringInsights_subscribe_throws_unauthorized_error() -> None:
    """Test subscribe endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "monitoring_insights.subscribe.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.subscribe(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/subscribe", None, 1)


def test_monitoringInsights_subscribe_throws_too_many_requests_error() -> None:
    """Test subscribe endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "monitoring_insights.subscribe.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.subscribe(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/subscribe", None, 1)


def test_monitoringInsights_subscribe_throws_internal_server_error() -> None:
    """Test subscribe endpoint error response (InternalServerError) with WireMock"""
    test_id = "monitoring_insights.subscribe.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.subscribe(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/subscribe", None, 1)


def test_monitoringInsights_subscribe_throws_client_request_error() -> None:
    """Test subscribe endpoint error response (ClientRequestError) with WireMock"""
    test_id = "monitoring_insights.subscribe.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.subscribe(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/subscribe", None, 1)


def test_monitoringInsights_subscribe_throws_server_error() -> None:
    """Test subscribe endpoint error response (ServerError) with WireMock"""
    test_id = "monitoring_insights.subscribe.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.subscribe(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/subscribe", None, 1)


def test_monitoringInsights_unsubscribe() -> None:
    """Test unsubscribe endpoint with WireMock"""
    test_id = "monitoring_insights.unsubscribe.0"
    client = get_client(test_id)
    client.monitoring_insights.unsubscribe(
        subscription_id="subscription_id",
    )
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/unsubscribe", None, 1)


def test_monitoringInsights_unsubscribe_throws_bad_request_error() -> None:
    """Test unsubscribe endpoint error response (BadRequestError) with WireMock"""
    test_id = "monitoring_insights.unsubscribe.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.unsubscribe(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/unsubscribe", None, 1)


def test_monitoringInsights_unsubscribe_throws_unauthorized_error() -> None:
    """Test unsubscribe endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "monitoring_insights.unsubscribe.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.unsubscribe(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/unsubscribe", None, 1)


def test_monitoringInsights_unsubscribe_throws_too_many_requests_error() -> None:
    """Test unsubscribe endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "monitoring_insights.unsubscribe.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.unsubscribe(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/unsubscribe", None, 1)


def test_monitoringInsights_unsubscribe_throws_internal_server_error() -> None:
    """Test unsubscribe endpoint error response (InternalServerError) with WireMock"""
    test_id = "monitoring_insights.unsubscribe.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.unsubscribe(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/unsubscribe", None, 1)


def test_monitoringInsights_unsubscribe_throws_client_request_error() -> None:
    """Test unsubscribe endpoint error response (ClientRequestError) with WireMock"""
    test_id = "monitoring_insights.unsubscribe.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.unsubscribe(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/unsubscribe", None, 1)


def test_monitoringInsights_unsubscribe_throws_server_error() -> None:
    """Test unsubscribe endpoint error response (ServerError) with WireMock"""
    test_id = "monitoring_insights.unsubscribe.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.unsubscribe(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/unsubscribe", None, 1)


def test_monitoringInsights_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "monitoring_insights.get.0"
    client = get_client(test_id)
    client.monitoring_insights.get(
        consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
    )
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/get", None, 1)


def test_monitoringInsights_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "monitoring_insights.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.get(
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/get", None, 1)


def test_monitoringInsights_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "monitoring_insights.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.get(
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/get", None, 1)


def test_monitoringInsights_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "monitoring_insights.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.get(
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/get", None, 1)


def test_monitoringInsights_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "monitoring_insights.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.get(
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/get", None, 1)


def test_monitoringInsights_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "monitoring_insights.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.get(
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/get", None, 1)


def test_monitoringInsights_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "monitoring_insights.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.monitoring_insights.get(
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/monitoring_insights/get", None, 1)
