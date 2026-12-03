import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_questionnaire_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "transfer.questionnaire.create.0"
    client = get_client(test_id)
    client.transfer.questionnaire.create(
        originator_client_id="originator_client_id",
        redirect_uri="redirect_uri",
    )
    verify_request_count(test_id, "POST", "/transfer/questionnaire/create", None, 1)


def test_transfer_questionnaire_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.questionnaire.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.questionnaire.create(
            originator_client_id="originator_client_id",
            redirect_uri="redirect_uri",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/questionnaire/create", None, 1)


def test_transfer_questionnaire_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.questionnaire.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.questionnaire.create(
            originator_client_id="originator_client_id",
            redirect_uri="redirect_uri",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/questionnaire/create", None, 1)


def test_transfer_questionnaire_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.questionnaire.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.questionnaire.create(
            originator_client_id="originator_client_id",
            redirect_uri="redirect_uri",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/questionnaire/create", None, 1)


def test_transfer_questionnaire_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.questionnaire.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.questionnaire.create(
            originator_client_id="originator_client_id",
            redirect_uri="redirect_uri",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/questionnaire/create", None, 1)


def test_transfer_questionnaire_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.questionnaire.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.questionnaire.create(
            originator_client_id="originator_client_id",
            redirect_uri="redirect_uri",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/questionnaire/create", None, 1)


def test_transfer_questionnaire_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.questionnaire.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.questionnaire.create(
            originator_client_id="originator_client_id",
            redirect_uri="redirect_uri",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/questionnaire/create", None, 1)
