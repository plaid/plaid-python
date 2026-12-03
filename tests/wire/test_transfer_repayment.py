import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_repayment_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "transfer.repayment.list_.0"
    client = get_client(test_id)
    client.transfer.repayment.list(
        start_date=datetime.datetime.fromisoformat("2022-01-10T12:34:56+00:00"),
        count=1,
    )
    verify_request_count(test_id, "POST", "/transfer/repayment/list", None, 1)


def test_transfer_repayment_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.repayment.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/repayment/list", None, 1)


def test_transfer_repayment_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.repayment.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/repayment/list", None, 1)


def test_transfer_repayment_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.repayment.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/repayment/list", None, 1)


def test_transfer_repayment_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.repayment.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/repayment/list", None, 1)


def test_transfer_repayment_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.repayment.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/repayment/list", None, 1)


def test_transfer_repayment_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.repayment.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/repayment/list", None, 1)


def test_transfer_repayment_list_returns() -> None:
    """Test listReturns endpoint with WireMock"""
    test_id = "transfer.repayment.list_returns.0"
    client = get_client(test_id)
    client.transfer.repayment.list_returns(
        repayment_id="d4bfce70-2470-4298-ae87-5e9b3e18bfaf",
        count=1,
    )
    verify_request_count(test_id, "POST", "/transfer/repayment/return/list", None, 1)


def test_transfer_repayment_list_returns_throws_bad_request_error() -> None:
    """Test listReturns endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.repayment.list_returns.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list_returns(
            repayment_id="repayment_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/repayment/return/list", None, 1)


def test_transfer_repayment_list_returns_throws_unauthorized_error() -> None:
    """Test listReturns endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.repayment.list_returns.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list_returns(
            repayment_id="repayment_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/repayment/return/list", None, 1)


def test_transfer_repayment_list_returns_throws_too_many_requests_error() -> None:
    """Test listReturns endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.repayment.list_returns.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list_returns(
            repayment_id="repayment_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/repayment/return/list", None, 1)


def test_transfer_repayment_list_returns_throws_internal_server_error() -> None:
    """Test listReturns endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.repayment.list_returns.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list_returns(
            repayment_id="repayment_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/repayment/return/list", None, 1)


def test_transfer_repayment_list_returns_throws_client_request_error() -> None:
    """Test listReturns endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.repayment.list_returns.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list_returns(
            repayment_id="repayment_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/repayment/return/list", None, 1)


def test_transfer_repayment_list_returns_throws_server_error() -> None:
    """Test listReturns endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.repayment.list_returns.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.repayment.list_returns(
            repayment_id="repayment_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/repayment/return/list", None, 1)
