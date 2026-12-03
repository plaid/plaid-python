import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_intent_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "transfer.intent.create.0"
    client = get_client(test_id)
    client.transfer.intent.create(
        mode="PAYMENT",
        amount="amount",
        description="description",
        user={"legal_name": "legal_name"},
    )
    verify_request_count(test_id, "POST", "/transfer/intent/create", None, 1)


def test_transfer_intent_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.intent.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.create(
            mode="PAYMENT",
            amount="amount",
            description="x",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/intent/create", None, 1)


def test_transfer_intent_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.intent.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.create(
            mode="PAYMENT",
            amount="amount",
            description="x",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/intent/create", None, 1)


def test_transfer_intent_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.intent.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.create(
            mode="PAYMENT",
            amount="amount",
            description="x",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/intent/create", None, 1)


def test_transfer_intent_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.intent.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.create(
            mode="PAYMENT",
            amount="amount",
            description="x",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/intent/create", None, 1)


def test_transfer_intent_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.intent.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.create(
            mode="PAYMENT",
            amount="amount",
            description="x",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/intent/create", None, 1)


def test_transfer_intent_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.intent.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.create(
            mode="PAYMENT",
            amount="amount",
            description="x",
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/intent/create", None, 1)


def test_transfer_intent_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "transfer.intent.get.0"
    client = get_client(test_id)
    client.transfer.intent.get(
        transfer_intent_id="transfer_intent_id",
    )
    verify_request_count(test_id, "POST", "/transfer/intent/get", None, 1)


def test_transfer_intent_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.intent.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.get(
            transfer_intent_id="transfer_intent_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/intent/get", None, 1)


def test_transfer_intent_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.intent.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.get(
            transfer_intent_id="transfer_intent_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/intent/get", None, 1)


def test_transfer_intent_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.intent.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.get(
            transfer_intent_id="transfer_intent_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/intent/get", None, 1)


def test_transfer_intent_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.intent.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.get(
            transfer_intent_id="transfer_intent_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/intent/get", None, 1)


def test_transfer_intent_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.intent.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.get(
            transfer_intent_id="transfer_intent_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/intent/get", None, 1)


def test_transfer_intent_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.intent.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.intent.get(
            transfer_intent_id="transfer_intent_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/intent/get", None, 1)
