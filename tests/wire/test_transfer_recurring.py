import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_recurring_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "transfer.recurring.get.0"
    client = get_client(test_id)
    client.transfer.recurring.get(
        recurring_transfer_id="recurring_transfer_id",
    )
    verify_request_count(test_id, "POST", "/transfer/recurring/get", None, 1)


def test_transfer_recurring_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.recurring.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.get(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/recurring/get", None, 1)


def test_transfer_recurring_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.recurring.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.get(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/recurring/get", None, 1)


def test_transfer_recurring_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.recurring.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.get(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/recurring/get", None, 1)


def test_transfer_recurring_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.recurring.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.get(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/recurring/get", None, 1)


def test_transfer_recurring_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.recurring.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.get(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/recurring/get", None, 1)


def test_transfer_recurring_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.recurring.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.get(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/recurring/get", None, 1)


def test_transfer_recurring_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "transfer.recurring.create.0"
    client = get_client(test_id)
    client.transfer.recurring.create(
        access_token="access_token",
        idempotency_key="idempotency_key",
        account_id="account_id",
        type="debit",
        network="ach",
        amount="amount",
        description="description",
        schedule={
            "interval_unit": "week",
            "interval_count": 1,
            "interval_execution_day": 1,
            "start_date": datetime.date.fromisoformat("2023-01-15"),
        },
        user={"legal_name": "legal_name"},
    )
    verify_request_count(test_id, "POST", "/transfer/recurring/create", None, 1)


def test_transfer_recurring_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.recurring.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.create(
            access_token="access_token",
            idempotency_key="idempotency_key",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            description="description",
            schedule={
                "interval_unit": "week",
                "interval_count": 1,
                "interval_execution_day": 1,
                "start_date": datetime.date.fromisoformat("2023-01-15"),
            },
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/recurring/create", None, 1)


def test_transfer_recurring_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.recurring.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.create(
            access_token="access_token",
            idempotency_key="idempotency_key",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            description="description",
            schedule={
                "interval_unit": "week",
                "interval_count": 1,
                "interval_execution_day": 1,
                "start_date": datetime.date.fromisoformat("2023-01-15"),
            },
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/recurring/create", None, 1)


def test_transfer_recurring_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.recurring.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.create(
            access_token="access_token",
            idempotency_key="idempotency_key",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            description="description",
            schedule={
                "interval_unit": "week",
                "interval_count": 1,
                "interval_execution_day": 1,
                "start_date": datetime.date.fromisoformat("2023-01-15"),
            },
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/recurring/create", None, 1)


def test_transfer_recurring_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.recurring.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.create(
            access_token="access_token",
            idempotency_key="idempotency_key",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            description="description",
            schedule={
                "interval_unit": "week",
                "interval_count": 1,
                "interval_execution_day": 1,
                "start_date": datetime.date.fromisoformat("2023-01-15"),
            },
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/recurring/create", None, 1)


def test_transfer_recurring_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.recurring.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.create(
            access_token="access_token",
            idempotency_key="idempotency_key",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            description="description",
            schedule={
                "interval_unit": "week",
                "interval_count": 1,
                "interval_execution_day": 1,
                "start_date": datetime.date.fromisoformat("2023-01-15"),
            },
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/recurring/create", None, 1)


def test_transfer_recurring_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.recurring.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.create(
            access_token="access_token",
            idempotency_key="idempotency_key",
            account_id="account_id",
            type="debit",
            network="ach",
            amount="amount",
            description="description",
            schedule={
                "interval_unit": "week",
                "interval_count": 1,
                "interval_execution_day": 1,
                "start_date": datetime.date.fromisoformat("2023-01-15"),
            },
            user={"legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/recurring/create", None, 1)


def test_transfer_recurring_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "transfer.recurring.list_.0"
    client = get_client(test_id)
    client.transfer.recurring.list()
    verify_request_count(test_id, "POST", "/transfer/recurring/list", None, 1)


def test_transfer_recurring_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.recurring.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/recurring/list", None, 1)


def test_transfer_recurring_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.recurring.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.list()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/recurring/list", None, 1)


def test_transfer_recurring_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.recurring.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.list()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/recurring/list", None, 1)


def test_transfer_recurring_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.recurring.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/recurring/list", None, 1)


def test_transfer_recurring_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.recurring.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/recurring/list", None, 1)


def test_transfer_recurring_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.recurring.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/recurring/list", None, 1)


def test_transfer_recurring_cancel() -> None:
    """Test cancel endpoint with WireMock"""
    test_id = "transfer.recurring.cancel.0"
    client = get_client(test_id)
    client.transfer.recurring.cancel(
        recurring_transfer_id="recurring_transfer_id",
    )
    verify_request_count(test_id, "POST", "/transfer/recurring/cancel", None, 1)


def test_transfer_recurring_cancel_throws_bad_request_error() -> None:
    """Test cancel endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.recurring.cancel.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.cancel(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/recurring/cancel", None, 1)


def test_transfer_recurring_cancel_throws_unauthorized_error() -> None:
    """Test cancel endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.recurring.cancel.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.cancel(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/recurring/cancel", None, 1)


def test_transfer_recurring_cancel_throws_too_many_requests_error() -> None:
    """Test cancel endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.recurring.cancel.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.cancel(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/recurring/cancel", None, 1)


def test_transfer_recurring_cancel_throws_internal_server_error() -> None:
    """Test cancel endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.recurring.cancel.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.cancel(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/recurring/cancel", None, 1)


def test_transfer_recurring_cancel_throws_client_request_error() -> None:
    """Test cancel endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.recurring.cancel.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.cancel(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/recurring/cancel", None, 1)


def test_transfer_recurring_cancel_throws_server_error() -> None:
    """Test cancel endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.recurring.cancel.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.recurring.cancel(
            recurring_transfer_id="recurring_transfer_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/recurring/cancel", None, 1)
