import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_refund_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "transfer.refund.create.0"
    client = get_client(test_id)
    client.transfer.refund.create(
        transfer_id="transfer_id",
        amount="amount",
        idempotency_key="idempotency_key",
    )
    verify_request_count(test_id, "POST", "/transfer/refund/create", None, 1)


def test_transfer_refund_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.refund.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.create(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/refund/create", None, 1)


def test_transfer_refund_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.refund.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.create(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/refund/create", None, 1)


def test_transfer_refund_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.refund.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.create(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/refund/create", None, 1)


def test_transfer_refund_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.refund.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.create(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/refund/create", None, 1)


def test_transfer_refund_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.refund.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.create(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/refund/create", None, 1)


def test_transfer_refund_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.refund.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.create(
            transfer_id="transfer_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/refund/create", None, 1)


def test_transfer_refund_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "transfer.refund.get.0"
    client = get_client(test_id)
    client.transfer.refund.get(
        refund_id="refund_id",
    )
    verify_request_count(test_id, "POST", "/transfer/refund/get", None, 1)


def test_transfer_refund_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.refund.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.get(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/refund/get", None, 1)


def test_transfer_refund_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.refund.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.get(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/refund/get", None, 1)


def test_transfer_refund_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.refund.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.get(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/refund/get", None, 1)


def test_transfer_refund_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.refund.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.get(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/refund/get", None, 1)


def test_transfer_refund_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.refund.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.get(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/refund/get", None, 1)


def test_transfer_refund_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.refund.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.get(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/refund/get", None, 1)


def test_transfer_refund_cancel() -> None:
    """Test cancel endpoint with WireMock"""
    test_id = "transfer.refund.cancel.0"
    client = get_client(test_id)
    client.transfer.refund.cancel(
        refund_id="refund_id",
    )
    verify_request_count(test_id, "POST", "/transfer/refund/cancel", None, 1)


def test_transfer_refund_cancel_throws_bad_request_error() -> None:
    """Test cancel endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.refund.cancel.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.cancel(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/refund/cancel", None, 1)


def test_transfer_refund_cancel_throws_unauthorized_error() -> None:
    """Test cancel endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.refund.cancel.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.cancel(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/refund/cancel", None, 1)


def test_transfer_refund_cancel_throws_too_many_requests_error() -> None:
    """Test cancel endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.refund.cancel.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.cancel(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/refund/cancel", None, 1)


def test_transfer_refund_cancel_throws_internal_server_error() -> None:
    """Test cancel endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.refund.cancel.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.cancel(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/refund/cancel", None, 1)


def test_transfer_refund_cancel_throws_client_request_error() -> None:
    """Test cancel endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.refund.cancel.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.cancel(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/refund/cancel", None, 1)


def test_transfer_refund_cancel_throws_server_error() -> None:
    """Test cancel endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.refund.cancel.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.refund.cancel(
            refund_id="refund_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/refund/cancel", None, 1)
