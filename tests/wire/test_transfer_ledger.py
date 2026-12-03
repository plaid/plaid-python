import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_ledger_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "transfer.ledger.get.0"
    client = get_client(test_id)
    client.transfer.ledger.get()
    verify_request_count(test_id, "POST", "/transfer/ledger/get", None, 1)


def test_transfer_ledger_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.ledger.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.get()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/get", None, 1)


def test_transfer_ledger_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.ledger.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.get()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/ledger/get", None, 1)


def test_transfer_ledger_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.ledger.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.get()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/ledger/get", None, 1)


def test_transfer_ledger_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.ledger.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.get()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/get", None, 1)


def test_transfer_ledger_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.ledger.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.get()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/get", None, 1)


def test_transfer_ledger_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.ledger.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.get()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/get", None, 1)


def test_transfer_ledger_distribute() -> None:
    """Test distribute endpoint with WireMock"""
    test_id = "transfer.ledger.distribute.0"
    client = get_client(test_id)
    client.transfer.ledger.distribute(
        from_ledger_id="from_ledger_id",
        to_ledger_id="to_ledger_id",
        amount="amount",
        idempotency_key="idempotency_key",
    )
    verify_request_count(test_id, "POST", "/transfer/ledger/distribute", None, 1)


def test_transfer_ledger_distribute_throws_bad_request_error() -> None:
    """Test distribute endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.ledger.distribute.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.distribute(
            from_ledger_id="from_ledger_id",
            to_ledger_id="to_ledger_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/distribute", None, 1)


def test_transfer_ledger_distribute_throws_unauthorized_error() -> None:
    """Test distribute endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.ledger.distribute.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.distribute(
            from_ledger_id="from_ledger_id",
            to_ledger_id="to_ledger_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/ledger/distribute", None, 1)


def test_transfer_ledger_distribute_throws_too_many_requests_error() -> None:
    """Test distribute endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.ledger.distribute.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.distribute(
            from_ledger_id="from_ledger_id",
            to_ledger_id="to_ledger_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/ledger/distribute", None, 1)


def test_transfer_ledger_distribute_throws_internal_server_error() -> None:
    """Test distribute endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.ledger.distribute.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.distribute(
            from_ledger_id="from_ledger_id",
            to_ledger_id="to_ledger_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/distribute", None, 1)


def test_transfer_ledger_distribute_throws_client_request_error() -> None:
    """Test distribute endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.ledger.distribute.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.distribute(
            from_ledger_id="from_ledger_id",
            to_ledger_id="to_ledger_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/distribute", None, 1)


def test_transfer_ledger_distribute_throws_server_error() -> None:
    """Test distribute endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.ledger.distribute.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.distribute(
            from_ledger_id="from_ledger_id",
            to_ledger_id="to_ledger_id",
            amount="amount",
            idempotency_key="idempotency_key",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/distribute", None, 1)


def test_transfer_ledger_deposit() -> None:
    """Test deposit endpoint with WireMock"""
    test_id = "transfer.ledger.deposit.0"
    client = get_client(test_id)
    client.transfer.ledger.deposit(
        amount="amount",
        idempotency_key="idempotency_key",
        network="ach",
    )
    verify_request_count(test_id, "POST", "/transfer/ledger/deposit", None, 1)


def test_transfer_ledger_deposit_throws_bad_request_error() -> None:
    """Test deposit endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.ledger.deposit.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.deposit(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/deposit", None, 1)


def test_transfer_ledger_deposit_throws_unauthorized_error() -> None:
    """Test deposit endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.ledger.deposit.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.deposit(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/ledger/deposit", None, 1)


def test_transfer_ledger_deposit_throws_too_many_requests_error() -> None:
    """Test deposit endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.ledger.deposit.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.deposit(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/ledger/deposit", None, 1)


def test_transfer_ledger_deposit_throws_internal_server_error() -> None:
    """Test deposit endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.ledger.deposit.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.deposit(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/deposit", None, 1)


def test_transfer_ledger_deposit_throws_client_request_error() -> None:
    """Test deposit endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.ledger.deposit.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.deposit(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/deposit", None, 1)


def test_transfer_ledger_deposit_throws_server_error() -> None:
    """Test deposit endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.ledger.deposit.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.deposit(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/deposit", None, 1)


def test_transfer_ledger_withdraw() -> None:
    """Test withdraw endpoint with WireMock"""
    test_id = "transfer.ledger.withdraw.0"
    client = get_client(test_id)
    client.transfer.ledger.withdraw(
        amount="amount",
        idempotency_key="idempotency_key",
        network="ach",
    )
    verify_request_count(test_id, "POST", "/transfer/ledger/withdraw", None, 1)


def test_transfer_ledger_withdraw_throws_bad_request_error() -> None:
    """Test withdraw endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.ledger.withdraw.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.withdraw(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/withdraw", None, 1)


def test_transfer_ledger_withdraw_throws_unauthorized_error() -> None:
    """Test withdraw endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.ledger.withdraw.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.withdraw(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/ledger/withdraw", None, 1)


def test_transfer_ledger_withdraw_throws_too_many_requests_error() -> None:
    """Test withdraw endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.ledger.withdraw.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.withdraw(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/ledger/withdraw", None, 1)


def test_transfer_ledger_withdraw_throws_internal_server_error() -> None:
    """Test withdraw endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.ledger.withdraw.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.withdraw(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/withdraw", None, 1)


def test_transfer_ledger_withdraw_throws_client_request_error() -> None:
    """Test withdraw endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.ledger.withdraw.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.withdraw(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/withdraw", None, 1)


def test_transfer_ledger_withdraw_throws_server_error() -> None:
    """Test withdraw endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.ledger.withdraw.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.withdraw(
            amount="amount",
            idempotency_key="idempotency_key",
            network="ach",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/withdraw", None, 1)


def test_transfer_ledger_list_events() -> None:
    """Test listEvents endpoint with WireMock"""
    test_id = "transfer.ledger.list_events.0"
    client = get_client(test_id)
    client.transfer.ledger.list_events()
    verify_request_count(test_id, "POST", "/transfer/ledger/event/list", None, 1)


def test_transfer_ledger_list_events_throws_bad_request_error() -> None:
    """Test listEvents endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.ledger.list_events.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.list_events()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/event/list", None, 1)


def test_transfer_ledger_list_events_throws_unauthorized_error() -> None:
    """Test listEvents endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.ledger.list_events.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.list_events()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/ledger/event/list", None, 1)


def test_transfer_ledger_list_events_throws_too_many_requests_error() -> None:
    """Test listEvents endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.ledger.list_events.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.list_events()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/ledger/event/list", None, 1)


def test_transfer_ledger_list_events_throws_internal_server_error() -> None:
    """Test listEvents endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.ledger.list_events.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.list_events()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/event/list", None, 1)


def test_transfer_ledger_list_events_throws_client_request_error() -> None:
    """Test listEvents endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.ledger.list_events.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.list_events()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/ledger/event/list", None, 1)


def test_transfer_ledger_list_events_throws_server_error() -> None:
    """Test listEvents endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.ledger.list_events.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.ledger.list_events()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/ledger/event/list", None, 1)
