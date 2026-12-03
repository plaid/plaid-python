import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_authorization_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "transfer.authorization.create.0"
    client = get_client(test_id)
    client.transfer.authorization.create(
        access_token="access_token",
        account_id="account_id",
        type="debit",
        network="ach",
        amount="amount",
        user={"legal_name": "legal_name"},
    )
    verify_request_count(test_id, "POST", "/transfer/authorization/create", None, 1)


def test_transfer_authorization_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.authorization.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.create(
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/authorization/create", None, 1)


def test_transfer_authorization_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.authorization.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.create(
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/authorization/create", None, 1)


def test_transfer_authorization_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.authorization.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.create(
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/authorization/create", None, 1)


def test_transfer_authorization_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.authorization.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.create(
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/authorization/create", None, 1)


def test_transfer_authorization_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.authorization.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.create(
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/authorization/create", None, 1)


def test_transfer_authorization_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.authorization.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.create(
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/authorization/create", None, 1)


def test_transfer_authorization_cancel() -> None:
    """Test cancel endpoint with WireMock"""
    test_id = "transfer.authorization.cancel.0"
    client = get_client(test_id)
    client.transfer.authorization.cancel(
        authorization_id="authorization_id",
    )
    verify_request_count(test_id, "POST", "/transfer/authorization/cancel", None, 1)


def test_transfer_authorization_cancel_throws_bad_request_error() -> None:
    """Test cancel endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.authorization.cancel.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.cancel(
            authorization_id="authorization_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/authorization/cancel", None, 1)


def test_transfer_authorization_cancel_throws_unauthorized_error() -> None:
    """Test cancel endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.authorization.cancel.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.cancel(
            authorization_id="authorization_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/authorization/cancel", None, 1)


def test_transfer_authorization_cancel_throws_too_many_requests_error() -> None:
    """Test cancel endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.authorization.cancel.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.cancel(
            authorization_id="authorization_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/authorization/cancel", None, 1)


def test_transfer_authorization_cancel_throws_internal_server_error() -> None:
    """Test cancel endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.authorization.cancel.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.cancel(
            authorization_id="authorization_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/authorization/cancel", None, 1)


def test_transfer_authorization_cancel_throws_client_request_error() -> None:
    """Test cancel endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.authorization.cancel.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.cancel(
            authorization_id="authorization_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/authorization/cancel", None, 1)


def test_transfer_authorization_cancel_throws_server_error() -> None:
    """Test cancel endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.authorization.cancel.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.authorization.cancel(
            authorization_id="authorization_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/authorization/cancel", None, 1)
