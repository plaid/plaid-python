import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "transfer.get.0"
    client = get_client(test_id)
    client.transfer.get()
    verify_request_count(test_id, "POST", "/transfer/get", None, 1)


def test_transfer_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.get()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/get", None, 1)


def test_transfer_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.get()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/get", None, 1)


def test_transfer_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.get()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/get", None, 1)


def test_transfer_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.get()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/get", None, 1)


def test_transfer_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.get()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/get", None, 1)


def test_transfer_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.get()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/get", None, 1)


def test_transfer_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "transfer.create.0"
    client = get_client(test_id)
    client.transfer.create(
        access_token="access_token",
        account_id="account_id",
        authorization_id="authorization_id",
        description="description",
    )
    verify_request_count(test_id, "POST", "/transfer/create", None, 1)


def test_transfer_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.create(
            access_token="access_token",
            account_id="account_id",
            authorization_id="authorization_id",
            description="description",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/create", None, 1)


def test_transfer_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.create(
            access_token="access_token",
            account_id="account_id",
            authorization_id="authorization_id",
            description="description",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/create", None, 1)


def test_transfer_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.create(
            access_token="access_token",
            account_id="account_id",
            authorization_id="authorization_id",
            description="description",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/create", None, 1)


def test_transfer_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.create(
            access_token="access_token",
            account_id="account_id",
            authorization_id="authorization_id",
            description="description",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/create", None, 1)


def test_transfer_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.create(
            access_token="access_token",
            account_id="account_id",
            authorization_id="authorization_id",
            description="description",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/create", None, 1)


def test_transfer_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.create(
            access_token="access_token",
            account_id="account_id",
            authorization_id="authorization_id",
            description="description",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/create", None, 1)


def test_transfer_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "transfer.list_.0"
    client = get_client(test_id)
    client.transfer.list()
    verify_request_count(test_id, "POST", "/transfer/list", None, 1)


def test_transfer_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/list", None, 1)


def test_transfer_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.list()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/list", None, 1)


def test_transfer_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.list()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/list", None, 1)


def test_transfer_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/list", None, 1)


def test_transfer_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/list", None, 1)


def test_transfer_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/list", None, 1)


def test_transfer_cancel() -> None:
    """Test cancel endpoint with WireMock"""
    test_id = "transfer.cancel.0"
    client = get_client(test_id)
    client.transfer.cancel(
        transfer_id="transfer_id",
    )
    verify_request_count(test_id, "POST", "/transfer/cancel", None, 1)


def test_transfer_cancel_throws_bad_request_error() -> None:
    """Test cancel endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.cancel.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.cancel(
            transfer_id="transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/cancel", None, 1)


def test_transfer_cancel_throws_unauthorized_error() -> None:
    """Test cancel endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.cancel.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.cancel(
            transfer_id="transfer_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/cancel", None, 1)


def test_transfer_cancel_throws_too_many_requests_error() -> None:
    """Test cancel endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.cancel.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.cancel(
            transfer_id="transfer_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/cancel", None, 1)


def test_transfer_cancel_throws_internal_server_error() -> None:
    """Test cancel endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.cancel.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.cancel(
            transfer_id="transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/cancel", None, 1)


def test_transfer_cancel_throws_client_request_error() -> None:
    """Test cancel endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.cancel.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.cancel(
            transfer_id="transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/cancel", None, 1)


def test_transfer_cancel_throws_server_error() -> None:
    """Test cancel endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.cancel.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.cancel(
            transfer_id="transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/cancel", None, 1)


def test_transfer_migrate_account() -> None:
    """Test migrateAccount endpoint with WireMock"""
    test_id = "transfer.migrate_account.0"
    client = get_client(test_id)
    client.transfer.migrate_account(
        account_number="account_number",
        routing_number="routing_number",
        account_type="account_type",
    )
    verify_request_count(test_id, "POST", "/transfer/migrate_account", None, 1)


def test_transfer_migrate_account_throws_bad_request_error() -> None:
    """Test migrateAccount endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.migrate_account.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/migrate_account", None, 1)


def test_transfer_migrate_account_throws_unauthorized_error() -> None:
    """Test migrateAccount endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.migrate_account.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/migrate_account", None, 1)


def test_transfer_migrate_account_throws_too_many_requests_error() -> None:
    """Test migrateAccount endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.migrate_account.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/migrate_account", None, 1)


def test_transfer_migrate_account_throws_internal_server_error() -> None:
    """Test migrateAccount endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.migrate_account.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/migrate_account", None, 1)


def test_transfer_migrate_account_throws_client_request_error() -> None:
    """Test migrateAccount endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.migrate_account.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/migrate_account", None, 1)


def test_transfer_migrate_account_throws_server_error() -> None:
    """Test migrateAccount endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.migrate_account.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.migrate_account(
            account_number="account_number",
            routing_number="routing_number",
            account_type="account_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/migrate_account", None, 1)


def test_transfer_recover_return() -> None:
    """Test recoverReturn endpoint with WireMock"""
    test_id = "transfer.recover_return.0"
    client = get_client(test_id)
    client.transfer.recover_return(
        transfer_id="transfer_id",
        amount="amount",
        idempotency_key="idempotency_key",
    )
    verify_request_count(test_id, "POST", "/transfer/return/recover", None, 1)


def test_transfer_recover_return_throws_bad_request_error() -> None:
    """Test recoverReturn endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.recover_return.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recover_return(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/return/recover", None, 1)


def test_transfer_recover_return_throws_unauthorized_error() -> None:
    """Test recoverReturn endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.recover_return.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recover_return(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/return/recover", None, 1)


def test_transfer_recover_return_throws_too_many_requests_error() -> None:
    """Test recoverReturn endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.recover_return.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recover_return(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/return/recover", None, 1)


def test_transfer_recover_return_throws_internal_server_error() -> None:
    """Test recoverReturn endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.recover_return.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recover_return(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/return/recover", None, 1)


def test_transfer_recover_return_throws_client_request_error() -> None:
    """Test recoverReturn endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.recover_return.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recover_return(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/return/recover", None, 1)


def test_transfer_recover_return_throws_server_error() -> None:
    """Test recoverReturn endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.recover_return.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recover_return(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/return/recover", None, 1)
