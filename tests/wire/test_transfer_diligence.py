import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_diligence_submit() -> None:
    """Test submit endpoint with WireMock"""
    test_id = "transfer.diligence.submit.0"
    client = get_client(test_id)
    client.transfer.diligence.submit(
        originator_client_id="originator_client_id",
        originator_diligence={
            "dba": "dba",
            "tax_id": "tax_id",
            "address": {
                "city": "city",
                "street": "street",
                "region": "region",
                "postal_code": "postal_code",
                "country_code": "country_code",
            },
            "website": "website",
            "naics_code": "naics_code",
            "funding_account": {"access_token": "access_token", "account_id": "account_id"},
        },
    )
    verify_request_count(test_id, "POST", "/transfer/diligence/submit", None, 1)


def test_transfer_diligence_submit_throws_bad_request_error() -> None:
    """Test submit endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.diligence.submit.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.diligence.submit(
            originator_client_id="originator_client_id",
            originator_diligence={
                "dba": "dba",
                "tax_id": "x",
                "address": {
                    "city": "city",
                    "street": "street",
                    "region": "region",
                    "postal_code": "postal_code",
                    "country_code": "country_code",
                },
                "website": "website",
                "naics_code": "banana",
                "funding_account": {"access_token": "access_token", "account_id": "account_id"},
            },
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/diligence/submit", None, 1)


def test_transfer_diligence_submit_throws_unauthorized_error() -> None:
    """Test submit endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.diligence.submit.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.diligence.submit(
            originator_client_id="originator_client_id",
            originator_diligence={
                "dba": "dba",
                "tax_id": "x",
                "address": {
                    "city": "city",
                    "street": "street",
                    "region": "region",
                    "postal_code": "postal_code",
                    "country_code": "country_code",
                },
                "website": "website",
                "naics_code": "banana",
                "funding_account": {"access_token": "access_token", "account_id": "account_id"},
            },
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/diligence/submit", None, 1)


def test_transfer_diligence_submit_throws_too_many_requests_error() -> None:
    """Test submit endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.diligence.submit.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.diligence.submit(
            originator_client_id="originator_client_id",
            originator_diligence={
                "dba": "dba",
                "tax_id": "x",
                "address": {
                    "city": "city",
                    "street": "street",
                    "region": "region",
                    "postal_code": "postal_code",
                    "country_code": "country_code",
                },
                "website": "website",
                "naics_code": "banana",
                "funding_account": {"access_token": "access_token", "account_id": "account_id"},
            },
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/diligence/submit", None, 1)


def test_transfer_diligence_submit_throws_internal_server_error() -> None:
    """Test submit endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.diligence.submit.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.diligence.submit(
            originator_client_id="originator_client_id",
            originator_diligence={
                "dba": "dba",
                "tax_id": "x",
                "address": {
                    "city": "city",
                    "street": "street",
                    "region": "region",
                    "postal_code": "postal_code",
                    "country_code": "country_code",
                },
                "website": "website",
                "naics_code": "banana",
                "funding_account": {"access_token": "access_token", "account_id": "account_id"},
            },
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/diligence/submit", None, 1)


def test_transfer_diligence_submit_throws_client_request_error() -> None:
    """Test submit endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.diligence.submit.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.diligence.submit(
            originator_client_id="originator_client_id",
            originator_diligence={
                "dba": "dba",
                "tax_id": "x",
                "address": {
                    "city": "city",
                    "street": "street",
                    "region": "region",
                    "postal_code": "postal_code",
                    "country_code": "country_code",
                },
                "website": "website",
                "naics_code": "banana",
                "funding_account": {"access_token": "access_token", "account_id": "account_id"},
            },
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/diligence/submit", None, 1)


def test_transfer_diligence_submit_throws_server_error() -> None:
    """Test submit endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.diligence.submit.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.diligence.submit(
            originator_client_id="originator_client_id",
            originator_diligence={
                "dba": "dba",
                "tax_id": "x",
                "address": {
                    "city": "city",
                    "street": "street",
                    "region": "region",
                    "postal_code": "postal_code",
                    "country_code": "country_code",
                },
                "website": "website",
                "naics_code": "banana",
                "funding_account": {"access_token": "access_token", "account_id": "account_id"},
            },
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/diligence/submit", None, 1)


def test_transfer_diligence_upload_document() -> None:
    """Test uploadDocument endpoint with WireMock"""
    test_id = "transfer.diligence.upload_document.0"
    client = get_client(test_id)
    client.transfer.diligence.upload_document(
        file="example_file",
        originator_client_id="originator_client_id",
        purpose="DUE_DILIGENCE",
    )
    verify_request_count(test_id, "POST", "/transfer/diligence/document/upload", None, 1)
