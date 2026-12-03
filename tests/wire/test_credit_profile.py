import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_credit_profile_get_report() -> None:
    """Test getReport endpoint with WireMock"""
    test_id = "credit.profile.get_report.0"
    client = get_client(test_id)
    client.credit.profile.get_report(
        user_id="user_id",
        consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        client_report_id="client_report_id",
        report_type="QUALIFY",
        inquiry_type="SOFT_INQUIRY",
        version="v1",
    )
    verify_request_count(test_id, "POST", "/cra/credit_profile/report/get", None, 1)


def test_credit_profile_get_report_throws_bad_request_error() -> None:
    """Test getReport endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.profile.get_report.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.profile.get_report(
            user_id="user_id",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
            client_report_id="client_report_id",
            report_type="QUALIFY",
            inquiry_type="SOFT_INQUIRY",
            version="v1",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/credit_profile/report/get", None, 1)


def test_credit_profile_get_report_throws_unauthorized_error() -> None:
    """Test getReport endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.profile.get_report.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.profile.get_report(
            user_id="user_id",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
            client_report_id="client_report_id",
            report_type="QUALIFY",
            inquiry_type="SOFT_INQUIRY",
            version="v1",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/credit_profile/report/get", None, 1)


def test_credit_profile_get_report_throws_too_many_requests_error() -> None:
    """Test getReport endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.profile.get_report.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.profile.get_report(
            user_id="user_id",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
            client_report_id="client_report_id",
            report_type="QUALIFY",
            inquiry_type="SOFT_INQUIRY",
            version="v1",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/credit_profile/report/get", None, 1)


def test_credit_profile_get_report_throws_internal_server_error() -> None:
    """Test getReport endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.profile.get_report.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.profile.get_report(
            user_id="user_id",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
            client_report_id="client_report_id",
            report_type="QUALIFY",
            inquiry_type="SOFT_INQUIRY",
            version="v1",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/credit_profile/report/get", None, 1)


def test_credit_profile_get_report_throws_client_request_error() -> None:
    """Test getReport endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.profile.get_report.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.profile.get_report(
            user_id="user_id",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
            client_report_id="client_report_id",
            report_type="QUALIFY",
            inquiry_type="SOFT_INQUIRY",
            version="v1",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/credit_profile/report/get", None, 1)


def test_credit_profile_get_report_throws_server_error() -> None:
    """Test getReport endpoint error response (ServerError) with WireMock"""
    test_id = "credit.profile.get_report.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.profile.get_report(
            user_id="user_id",
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
            client_report_id="client_report_id",
            report_type="QUALIFY",
            inquiry_type="SOFT_INQUIRY",
            version="v1",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/credit_profile/report/get", None, 1)
