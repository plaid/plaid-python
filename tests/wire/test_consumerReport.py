import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_consumerReport_get_pdf() -> None:
    """Test getPdf endpoint error response (BadRequestError) with WireMock"""
    test_id = "consumer_report.get_pdf.0"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.consumer_report.get_pdf(
            user_token="user_token",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/consumer_report/pdf/get", None, 1)


def test_consumerReport_get_pdf_throws_unauthorized_error() -> None:
    """Test getPdf endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "consumer_report.get_pdf.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.consumer_report.get_pdf(
            user_token="user_token",
        ):
            pass
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/consumer_report/pdf/get", None, 1)


def test_consumerReport_get_pdf_throws_too_many_requests_error() -> None:
    """Test getPdf endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "consumer_report.get_pdf.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.consumer_report.get_pdf(
            user_token="user_token",
        ):
            pass
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/consumer_report/pdf/get", None, 1)


def test_consumerReport_get_pdf_throws_internal_server_error() -> None:
    """Test getPdf endpoint error response (InternalServerError) with WireMock"""
    test_id = "consumer_report.get_pdf.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.consumer_report.get_pdf(
            user_token="user_token",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/consumer_report/pdf/get", None, 1)


def test_consumerReport_get_pdf_throws_client_request_error() -> None:
    """Test getPdf endpoint error response (ClientRequestError) with WireMock"""
    test_id = "consumer_report.get_pdf.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.consumer_report.get_pdf(
            user_token="user_token",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/consumer_report/pdf/get", None, 1)


def test_consumerReport_get_pdf_throws_server_error() -> None:
    """Test getPdf endpoint error response (ServerError) with WireMock"""
    test_id = "consumer_report.get_pdf.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.consumer_report.get_pdf(
            user_token="user_token",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/consumer_report/pdf/get", None, 1)
