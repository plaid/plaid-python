import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_craReport_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "cra_report.create.0"
    client = get_client(test_id)
    client.cra_report.create(
        user_id="user_id",
        products=[{"product": "cra_base_report", "version": "version"}],
        scope="PLAID_NETWORK",
        decision_stage="PREQUALIFICATION",
        consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
    )
    verify_request_count(test_id, "POST", "/cra/report/create", None, 1)


def test_craReport_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "cra_report.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.create(
            user_id="user_id",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
            scope="PLAID_NETWORK",
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/report/create", None, 1)


def test_craReport_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "cra_report.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.create(
            user_id="user_id",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
            scope="PLAID_NETWORK",
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/report/create", None, 1)


def test_craReport_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "cra_report.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.create(
            user_id="user_id",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
            scope="PLAID_NETWORK",
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/report/create", None, 1)


def test_craReport_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "cra_report.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.create(
            user_id="user_id",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
            scope="PLAID_NETWORK",
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/report/create", None, 1)


def test_craReport_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "cra_report.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.create(
            user_id="user_id",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
            scope="PLAID_NETWORK",
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/report/create", None, 1)


def test_craReport_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "cra_report.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.create(
            user_id="user_id",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
            scope="PLAID_NETWORK",
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/report/create", None, 1)


def test_craReport_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "cra_report.get.0"
    client = get_client(test_id)
    client.cra_report.get(
        user_id="user_id",
        products=[{"product": "cra_qualify", "version": "version"}],
        decision_stage="PREQUALIFICATION",
        consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
    )
    verify_request_count(test_id, "POST", "/cra/report/get", None, 1)


def test_craReport_get_example2() -> None:
    """Test get endpoint (example-2 example) with WireMock"""
    test_id = "cra_report.get.1"
    client = get_client(test_id)
    client.cra_report.get(
        user_id="user_id",
        products=[{"product": "cra_qualify", "version": "version"}],
        decision_stage="PREQUALIFICATION",
        consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
    )
    verify_request_count(test_id, "POST", "/cra/report/get", None, 1)


def test_craReport_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "cra_report.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.get(
            user_id="user_id",
            products=[
                {"product": "cra_qualify", "version": "version"},
                {"product": "cra_qualify", "version": "version"},
            ],
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/report/get", None, 1)


def test_craReport_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "cra_report.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.get(
            user_id="user_id",
            products=[
                {"product": "cra_qualify", "version": "version"},
                {"product": "cra_qualify", "version": "version"},
            ],
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/report/get", None, 1)


def test_craReport_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "cra_report.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.get(
            user_id="user_id",
            products=[
                {"product": "cra_qualify", "version": "version"},
                {"product": "cra_qualify", "version": "version"},
            ],
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/report/get", None, 1)


def test_craReport_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "cra_report.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.get(
            user_id="user_id",
            products=[
                {"product": "cra_qualify", "version": "version"},
                {"product": "cra_qualify", "version": "version"},
            ],
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/report/get", None, 1)


def test_craReport_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "cra_report.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.get(
            user_id="user_id",
            products=[
                {"product": "cra_qualify", "version": "version"},
                {"product": "cra_qualify", "version": "version"},
            ],
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/report/get", None, 1)


def test_craReport_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "cra_report.get.7"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.cra_report.get(
            user_id="user_id",
            products=[
                {"product": "cra_qualify", "version": "version"},
                {"product": "cra_qualify", "version": "version"},
            ],
            decision_stage="PREQUALIFICATION",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/report/get", None, 1)
