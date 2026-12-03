import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_incomeVerification_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "income_verification.create.0"
    client = get_client(test_id)
    client.income_verification.create(
        webhook="webhook",
    )
    verify_request_count(test_id, "POST", "/income/verification/create", None, 1)


def test_incomeVerification_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "income_verification.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.create(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/create", None, 1)


def test_incomeVerification_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "income_verification.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.create(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/income/verification/create", None, 1)


def test_incomeVerification_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "income_verification.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.create(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/income/verification/create", None, 1)


def test_incomeVerification_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "income_verification.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.create(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/create", None, 1)


def test_incomeVerification_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "income_verification.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.create(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/create", None, 1)


def test_incomeVerification_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "income_verification.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.create(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/create", None, 1)


def test_incomeVerification_get_paystubs() -> None:
    """Test getPaystubs endpoint with WireMock"""
    test_id = "income_verification.get_paystubs.0"
    client = get_client(test_id)
    client.income_verification.get_paystubs()
    verify_request_count(test_id, "POST", "/income/verification/paystubs/get", None, 1)


def test_incomeVerification_get_paystubs_throws_bad_request_error() -> None:
    """Test getPaystubs endpoint error response (BadRequestError) with WireMock"""
    test_id = "income_verification.get_paystubs.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_paystubs()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/paystubs/get", None, 1)


def test_incomeVerification_get_paystubs_throws_unauthorized_error() -> None:
    """Test getPaystubs endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "income_verification.get_paystubs.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_paystubs()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/income/verification/paystubs/get", None, 1)


def test_incomeVerification_get_paystubs_throws_too_many_requests_error() -> None:
    """Test getPaystubs endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "income_verification.get_paystubs.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_paystubs()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/income/verification/paystubs/get", None, 1)


def test_incomeVerification_get_paystubs_throws_internal_server_error() -> None:
    """Test getPaystubs endpoint error response (InternalServerError) with WireMock"""
    test_id = "income_verification.get_paystubs.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_paystubs()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/paystubs/get", None, 1)


def test_incomeVerification_get_paystubs_throws_client_request_error() -> None:
    """Test getPaystubs endpoint error response (ClientRequestError) with WireMock"""
    test_id = "income_verification.get_paystubs.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_paystubs()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/paystubs/get", None, 1)


def test_incomeVerification_get_paystubs_throws_server_error() -> None:
    """Test getPaystubs endpoint error response (ServerError) with WireMock"""
    test_id = "income_verification.get_paystubs.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_paystubs()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/paystubs/get", None, 1)


def test_incomeVerification_download_documents() -> None:
    """Test downloadDocuments endpoint error response (BadRequestError) with WireMock"""
    test_id = "income_verification.download_documents.0"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.income_verification.download_documents():
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/documents/download", None, 1)


def test_incomeVerification_download_documents_throws_unauthorized_error() -> None:
    """Test downloadDocuments endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "income_verification.download_documents.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.income_verification.download_documents():
            pass
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/income/verification/documents/download", None, 1)


def test_incomeVerification_download_documents_throws_too_many_requests_error() -> None:
    """Test downloadDocuments endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "income_verification.download_documents.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.income_verification.download_documents():
            pass
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/income/verification/documents/download", None, 1)


def test_incomeVerification_download_documents_throws_internal_server_error() -> None:
    """Test downloadDocuments endpoint error response (InternalServerError) with WireMock"""
    test_id = "income_verification.download_documents.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.income_verification.download_documents():
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/documents/download", None, 1)


def test_incomeVerification_download_documents_throws_client_request_error() -> None:
    """Test downloadDocuments endpoint error response (ClientRequestError) with WireMock"""
    test_id = "income_verification.download_documents.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.income_verification.download_documents():
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/documents/download", None, 1)


def test_incomeVerification_download_documents_throws_server_error() -> None:
    """Test downloadDocuments endpoint error response (ServerError) with WireMock"""
    test_id = "income_verification.download_documents.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.income_verification.download_documents():
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/documents/download", None, 1)


def test_incomeVerification_get_taxforms() -> None:
    """Test getTaxforms endpoint with WireMock"""
    test_id = "income_verification.get_taxforms.0"
    client = get_client(test_id)
    client.income_verification.get_taxforms()
    verify_request_count(test_id, "POST", "/income/verification/taxforms/get", None, 1)


def test_incomeVerification_get_taxforms_throws_bad_request_error() -> None:
    """Test getTaxforms endpoint error response (BadRequestError) with WireMock"""
    test_id = "income_verification.get_taxforms.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_taxforms()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/taxforms/get", None, 1)


def test_incomeVerification_get_taxforms_throws_unauthorized_error() -> None:
    """Test getTaxforms endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "income_verification.get_taxforms.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_taxforms()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/income/verification/taxforms/get", None, 1)


def test_incomeVerification_get_taxforms_throws_too_many_requests_error() -> None:
    """Test getTaxforms endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "income_verification.get_taxforms.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_taxforms()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/income/verification/taxforms/get", None, 1)


def test_incomeVerification_get_taxforms_throws_internal_server_error() -> None:
    """Test getTaxforms endpoint error response (InternalServerError) with WireMock"""
    test_id = "income_verification.get_taxforms.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_taxforms()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/taxforms/get", None, 1)


def test_incomeVerification_get_taxforms_throws_client_request_error() -> None:
    """Test getTaxforms endpoint error response (ClientRequestError) with WireMock"""
    test_id = "income_verification.get_taxforms.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_taxforms()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/taxforms/get", None, 1)


def test_incomeVerification_get_taxforms_throws_server_error() -> None:
    """Test getTaxforms endpoint error response (ServerError) with WireMock"""
    test_id = "income_verification.get_taxforms.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.get_taxforms()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/taxforms/get", None, 1)


def test_incomeVerification_precheck() -> None:
    """Test precheck endpoint with WireMock"""
    test_id = "income_verification.precheck.0"
    client = get_client(test_id)
    client.income_verification.precheck()
    verify_request_count(test_id, "POST", "/income/verification/precheck", None, 1)


def test_incomeVerification_precheck_throws_bad_request_error() -> None:
    """Test precheck endpoint error response (BadRequestError) with WireMock"""
    test_id = "income_verification.precheck.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.precheck()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/precheck", None, 1)


def test_incomeVerification_precheck_throws_unauthorized_error() -> None:
    """Test precheck endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "income_verification.precheck.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.precheck()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/income/verification/precheck", None, 1)


def test_incomeVerification_precheck_throws_too_many_requests_error() -> None:
    """Test precheck endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "income_verification.precheck.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.precheck()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/income/verification/precheck", None, 1)


def test_incomeVerification_precheck_throws_internal_server_error() -> None:
    """Test precheck endpoint error response (InternalServerError) with WireMock"""
    test_id = "income_verification.precheck.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.precheck()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/precheck", None, 1)


def test_incomeVerification_precheck_throws_client_request_error() -> None:
    """Test precheck endpoint error response (ClientRequestError) with WireMock"""
    test_id = "income_verification.precheck.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.precheck()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/income/verification/precheck", None, 1)


def test_incomeVerification_precheck_throws_server_error() -> None:
    """Test precheck endpoint error response (ServerError) with WireMock"""
    test_id = "income_verification.precheck.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.income_verification.precheck()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/income/verification/precheck", None, 1)
