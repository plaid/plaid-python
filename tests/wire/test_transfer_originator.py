import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_originator_update_funding_account() -> None:
    """Test updateFundingAccount endpoint with WireMock"""
    test_id = "transfer.originator.update_funding_account.0"
    client = get_client(test_id)
    client.transfer.originator.update_funding_account(
        originator_client_id="originator_client_id",
        funding_account={"access_token": "access_token", "account_id": "account_id"},
    )
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/update", None, 1)


def test_transfer_originator_update_funding_account_throws_bad_request_error() -> None:
    """Test updateFundingAccount endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.originator.update_funding_account.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.update_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/update", None, 1)


def test_transfer_originator_update_funding_account_throws_unauthorized_error() -> None:
    """Test updateFundingAccount endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.originator.update_funding_account.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.update_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/update", None, 1)


def test_transfer_originator_update_funding_account_throws_too_many_requests_error() -> None:
    """Test updateFundingAccount endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.originator.update_funding_account.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.update_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/update", None, 1)


def test_transfer_originator_update_funding_account_throws_internal_server_error() -> None:
    """Test updateFundingAccount endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.originator.update_funding_account.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.update_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/update", None, 1)


def test_transfer_originator_update_funding_account_throws_client_request_error() -> None:
    """Test updateFundingAccount endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.originator.update_funding_account.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.update_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/update", None, 1)


def test_transfer_originator_update_funding_account_throws_server_error() -> None:
    """Test updateFundingAccount endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.originator.update_funding_account.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.update_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/update", None, 1)


def test_transfer_originator_create_funding_account() -> None:
    """Test createFundingAccount endpoint with WireMock"""
    test_id = "transfer.originator.create_funding_account.0"
    client = get_client(test_id)
    client.transfer.originator.create_funding_account(
        originator_client_id="originator_client_id",
        funding_account={"access_token": "access_token", "account_id": "account_id"},
    )
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/create", None, 1)


def test_transfer_originator_create_funding_account_throws_bad_request_error() -> None:
    """Test createFundingAccount endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.originator.create_funding_account.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/create", None, 1)


def test_transfer_originator_create_funding_account_throws_unauthorized_error() -> None:
    """Test createFundingAccount endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.originator.create_funding_account.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/create", None, 1)


def test_transfer_originator_create_funding_account_throws_too_many_requests_error() -> None:
    """Test createFundingAccount endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.originator.create_funding_account.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/create", None, 1)


def test_transfer_originator_create_funding_account_throws_internal_server_error() -> None:
    """Test createFundingAccount endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.originator.create_funding_account.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/create", None, 1)


def test_transfer_originator_create_funding_account_throws_client_request_error() -> None:
    """Test createFundingAccount endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.originator.create_funding_account.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/create", None, 1)


def test_transfer_originator_create_funding_account_throws_server_error() -> None:
    """Test createFundingAccount endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.originator.create_funding_account.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create_funding_account(
            originator_client_id="originator_client_id",
            funding_account={"access_token": "access_token", "account_id": "account_id"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/funding_account/create", None, 1)


def test_transfer_originator_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "transfer.originator.create.0"
    client = get_client(test_id)
    client.transfer.originator.create(
        company_name="company_name",
    )
    verify_request_count(test_id, "POST", "/transfer/originator/create", None, 1)


def test_transfer_originator_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.originator.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create(
            company_name="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/create", None, 1)


def test_transfer_originator_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.originator.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create(
            company_name="x",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/originator/create", None, 1)


def test_transfer_originator_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.originator.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create(
            company_name="x",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/originator/create", None, 1)


def test_transfer_originator_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.originator.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create(
            company_name="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/create", None, 1)


def test_transfer_originator_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.originator.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create(
            company_name="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/create", None, 1)


def test_transfer_originator_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.originator.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.create(
            company_name="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/create", None, 1)


def test_transfer_originator_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "transfer.originator.get.0"
    client = get_client(test_id)
    client.transfer.originator.get(
        originator_client_id="originator_client_id",
    )
    verify_request_count(test_id, "POST", "/transfer/originator/get", None, 1)


def test_transfer_originator_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.originator.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.get(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/get", None, 1)


def test_transfer_originator_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.originator.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.get(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/originator/get", None, 1)


def test_transfer_originator_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.originator.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.get(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/originator/get", None, 1)


def test_transfer_originator_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.originator.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.get(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/get", None, 1)


def test_transfer_originator_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.originator.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.get(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/get", None, 1)


def test_transfer_originator_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.originator.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.get(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/get", None, 1)


def test_transfer_originator_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "transfer.originator.list_.0"
    client = get_client(test_id)
    client.transfer.originator.list()
    verify_request_count(test_id, "POST", "/transfer/originator/list", None, 1)


def test_transfer_originator_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.originator.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/list", None, 1)


def test_transfer_originator_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.originator.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.list()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/originator/list", None, 1)


def test_transfer_originator_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.originator.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.list()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/originator/list", None, 1)


def test_transfer_originator_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.originator.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/list", None, 1)


def test_transfer_originator_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.originator.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/originator/list", None, 1)


def test_transfer_originator_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.originator.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.originator.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/originator/list", None, 1)
