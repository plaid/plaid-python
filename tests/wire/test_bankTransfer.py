import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_bankTransfer_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "bank_transfer.get.0"
    client = get_client(test_id)
    client.bank_transfer.get(
        bank_transfer_id="bank_transfer_id",
    )
    verify_request_count(test_id, "POST", "/bank_transfer/get", None, 1)


def test_bankTransfer_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "bank_transfer.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.get(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/get", None, 1)


def test_bankTransfer_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "bank_transfer.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.get(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/bank_transfer/get", None, 1)


def test_bankTransfer_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "bank_transfer.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.get(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/bank_transfer/get", None, 1)


def test_bankTransfer_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "bank_transfer.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.get(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/get", None, 1)


def test_bankTransfer_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "bank_transfer.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.get(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/get", None, 1)


def test_bankTransfer_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "bank_transfer.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.get(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/get", None, 1)


def test_bankTransfer_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "bank_transfer.create.0"
    client = get_client(test_id)
    client.bank_transfer.create(
        idempotency_key="idempotency_key",
        access_token="access_token",
        account_id="account_id",
        type="debit",
        network="ach",
        amount="amount",
        iso_currency_code="iso_currency_code",
        description="description",
        user={"legal_name": "legal_name"},
    )
    verify_request_count(test_id, "POST", "/bank_transfer/create", None, 1)


def test_bankTransfer_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "bank_transfer.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.create(
            idempotency_key="idempotency_key",
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/create", None, 1)


def test_bankTransfer_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "bank_transfer.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.create(
            idempotency_key="idempotency_key",
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/bank_transfer/create", None, 1)


def test_bankTransfer_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "bank_transfer.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.create(
            idempotency_key="idempotency_key",
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/bank_transfer/create", None, 1)


def test_bankTransfer_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "bank_transfer.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.create(
            idempotency_key="idempotency_key",
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/create", None, 1)


def test_bankTransfer_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "bank_transfer.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.create(
            idempotency_key="idempotency_key",
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/create", None, 1)


def test_bankTransfer_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "bank_transfer.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.create(
            idempotency_key="idempotency_key",
            access_token="access_token",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            iso_currency_code="iso_currency_code",
            description="description",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/create", None, 1)


def test_bankTransfer_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "bank_transfer.list_.0"
    client = get_client(test_id)
    client.bank_transfer.list()
    verify_request_count(test_id, "POST", "/bank_transfer/list", None, 1)


def test_bankTransfer_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "bank_transfer.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/list", None, 1)


def test_bankTransfer_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "bank_transfer.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.list()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/bank_transfer/list", None, 1)


def test_bankTransfer_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "bank_transfer.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.list()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/bank_transfer/list", None, 1)


def test_bankTransfer_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "bank_transfer.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/list", None, 1)


def test_bankTransfer_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "bank_transfer.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/list", None, 1)


def test_bankTransfer_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "bank_transfer.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/list", None, 1)


def test_bankTransfer_cancel() -> None:
    """Test cancel endpoint with WireMock"""
    test_id = "bank_transfer.cancel.0"
    client = get_client(test_id)
    client.bank_transfer.cancel(
        bank_transfer_id="bank_transfer_id",
    )
    verify_request_count(test_id, "POST", "/bank_transfer/cancel", None, 1)


def test_bankTransfer_cancel_throws_bad_request_error() -> None:
    """Test cancel endpoint error response (BadRequestError) with WireMock"""
    test_id = "bank_transfer.cancel.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.cancel(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/cancel", None, 1)


def test_bankTransfer_cancel_throws_unauthorized_error() -> None:
    """Test cancel endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "bank_transfer.cancel.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.cancel(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/bank_transfer/cancel", None, 1)


def test_bankTransfer_cancel_throws_too_many_requests_error() -> None:
    """Test cancel endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "bank_transfer.cancel.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.cancel(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/bank_transfer/cancel", None, 1)


def test_bankTransfer_cancel_throws_internal_server_error() -> None:
    """Test cancel endpoint error response (InternalServerError) with WireMock"""
    test_id = "bank_transfer.cancel.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.cancel(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/cancel", None, 1)


def test_bankTransfer_cancel_throws_client_request_error() -> None:
    """Test cancel endpoint error response (ClientRequestError) with WireMock"""
    test_id = "bank_transfer.cancel.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.cancel(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/cancel", None, 1)


def test_bankTransfer_cancel_throws_server_error() -> None:
    """Test cancel endpoint error response (ServerError) with WireMock"""
    test_id = "bank_transfer.cancel.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.cancel(
            bank_transfer_id="bank_transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/cancel", None, 1)


def test_bankTransfer_migrate_account() -> None:
    """Test migrateAccount endpoint with WireMock"""
    test_id = "bank_transfer.migrate_account.0"
    client = get_client(test_id)
    client.bank_transfer.migrate_account(
        account_number="account_number",
        routing_number="routing_number",
        account_type="account_type",
    )
    verify_request_count(test_id, "POST", "/bank_transfer/migrate_account", None, 1)


def test_bankTransfer_migrate_account_throws_bad_request_error() -> None:
    """Test migrateAccount endpoint error response (BadRequestError) with WireMock"""
    test_id = "bank_transfer.migrate_account.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/migrate_account", None, 1)


def test_bankTransfer_migrate_account_throws_unauthorized_error() -> None:
    """Test migrateAccount endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "bank_transfer.migrate_account.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/bank_transfer/migrate_account", None, 1)


def test_bankTransfer_migrate_account_throws_too_many_requests_error() -> None:
    """Test migrateAccount endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "bank_transfer.migrate_account.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/bank_transfer/migrate_account", None, 1)


def test_bankTransfer_migrate_account_throws_internal_server_error() -> None:
    """Test migrateAccount endpoint error response (InternalServerError) with WireMock"""
    test_id = "bank_transfer.migrate_account.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/migrate_account", None, 1)


def test_bankTransfer_migrate_account_throws_client_request_error() -> None:
    """Test migrateAccount endpoint error response (ClientRequestError) with WireMock"""
    test_id = "bank_transfer.migrate_account.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/bank_transfer/migrate_account", None, 1)


def test_bankTransfer_migrate_account_throws_server_error() -> None:
    """Test migrateAccount endpoint error response (ServerError) with WireMock"""
    test_id = "bank_transfer.migrate_account.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.bank_transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/bank_transfer/migrate_account", None, 1)
