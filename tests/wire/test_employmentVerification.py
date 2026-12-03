import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_employmentVerification_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "employment_verification.get.0"
    client = get_client(test_id)
    client.employment_verification.get(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/employment/verification/get", None, 1)


def test_employmentVerification_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "employment_verification.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employment_verification.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/employment/verification/get", None, 1)


def test_employmentVerification_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "employment_verification.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employment_verification.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/employment/verification/get", None, 1)


def test_employmentVerification_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "employment_verification.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employment_verification.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/employment/verification/get", None, 1)


def test_employmentVerification_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "employment_verification.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employment_verification.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/employment/verification/get", None, 1)


def test_employmentVerification_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "employment_verification.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employment_verification.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/employment/verification/get", None, 1)


def test_employmentVerification_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "employment_verification.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employment_verification.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/employment/verification/get", None, 1)
