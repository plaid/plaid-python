import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_user_refresh_transactions() -> None:
    """Test refreshTransactions endpoint with WireMock"""
    test_id = "user.refresh_transactions.0"
    client = get_client(test_id)
    client.user.refresh_transactions(
        user_id="usr_8c3ZbDBYjaqUXZ",
    )
    verify_request_count(test_id, "POST", "/user/transactions/refresh", None, 1)


def test_user_refresh_transactions_throws_bad_request_error() -> None:
    """Test refreshTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.refresh_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_transactions(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/transactions/refresh", None, 1)


def test_user_refresh_transactions_throws_unauthorized_error() -> None:
    """Test refreshTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.refresh_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_transactions(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/transactions/refresh", None, 1)


def test_user_refresh_transactions_throws_too_many_requests_error() -> None:
    """Test refreshTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.refresh_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_transactions(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/transactions/refresh", None, 1)


def test_user_refresh_transactions_throws_internal_server_error() -> None:
    """Test refreshTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.refresh_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_transactions(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/transactions/refresh", None, 1)


def test_user_refresh_transactions_throws_client_request_error() -> None:
    """Test refreshTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.refresh_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_transactions(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/transactions/refresh", None, 1)


def test_user_refresh_transactions_throws_server_error() -> None:
    """Test refreshTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "user.refresh_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_transactions(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/transactions/refresh", None, 1)


def test_user_refresh_financial_data() -> None:
    """Test refreshFinancialData endpoint with WireMock"""
    test_id = "user.refresh_financial_data.0"
    client = get_client(test_id)
    client.user.refresh_financial_data(
        user_id="usr_8c3ZbDBYjaqUXZ",
    )
    verify_request_count(test_id, "POST", "/user/financial_data/refresh", None, 1)


def test_user_refresh_financial_data_throws_bad_request_error() -> None:
    """Test refreshFinancialData endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.refresh_financial_data.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_financial_data(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/financial_data/refresh", None, 1)


def test_user_refresh_financial_data_throws_unauthorized_error() -> None:
    """Test refreshFinancialData endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.refresh_financial_data.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_financial_data(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/financial_data/refresh", None, 1)


def test_user_refresh_financial_data_throws_too_many_requests_error() -> None:
    """Test refreshFinancialData endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.refresh_financial_data.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_financial_data(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/financial_data/refresh", None, 1)


def test_user_refresh_financial_data_throws_internal_server_error() -> None:
    """Test refreshFinancialData endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.refresh_financial_data.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_financial_data(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/financial_data/refresh", None, 1)


def test_user_refresh_financial_data_throws_client_request_error() -> None:
    """Test refreshFinancialData endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.refresh_financial_data.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_financial_data(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/financial_data/refresh", None, 1)


def test_user_refresh_financial_data_throws_server_error() -> None:
    """Test refreshFinancialData endpoint error response (ServerError) with WireMock"""
    test_id = "user.refresh_financial_data.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.refresh_financial_data(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/financial_data/refresh", None, 1)


def test_user_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "user.create.0"
    client = get_client(test_id)
    client.user.create(
        client_user_id="client_user_id",
    )
    verify_request_count(test_id, "POST", "/user/create", None, 1)


def test_user_create_example2() -> None:
    """Test create endpoint (example-2 example) with WireMock"""
    test_id = "user.create.1"
    client = get_client(test_id)
    client.user.create(
        client_user_id="client_user_id",
    )
    verify_request_count(test_id, "POST", "/user/create", None, 1)


def test_user_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create(
            client_user_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/create", None, 1)


def test_user_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create(
            client_user_id="x",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/create", None, 1)


def test_user_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create(
            client_user_id="x",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/create", None, 1)


def test_user_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create(
            client_user_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/create", None, 1)


def test_user_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create(
            client_user_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/create", None, 1)


def test_user_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "user.create.7"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create(
            client_user_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/create", None, 1)


def test_user_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "user.get.0"
    client = get_client(test_id)
    client.user.get(
        user_id="user_id",
    )
    verify_request_count(test_id, "POST", "/user/get", None, 1)


def test_user_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/get", None, 1)


def test_user_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/get", None, 1)


def test_user_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/get", None, 1)


def test_user_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/get", None, 1)


def test_user_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/get", None, 1)


def test_user_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "user.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/get", None, 1)


def test_user_remove_identity() -> None:
    """Test removeIdentity endpoint with WireMock"""
    test_id = "user.remove_identity.0"
    client = get_client(test_id)
    client.user.remove_identity(
        user_id="user_id",
    )
    verify_request_count(test_id, "POST", "/user/identity/remove", None, 1)


def test_user_remove_identity_throws_bad_request_error() -> None:
    """Test removeIdentity endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.remove_identity.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_identity(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/identity/remove", None, 1)


def test_user_remove_identity_throws_unauthorized_error() -> None:
    """Test removeIdentity endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.remove_identity.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_identity(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/identity/remove", None, 1)


def test_user_remove_identity_throws_too_many_requests_error() -> None:
    """Test removeIdentity endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.remove_identity.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_identity(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/identity/remove", None, 1)


def test_user_remove_identity_throws_internal_server_error() -> None:
    """Test removeIdentity endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.remove_identity.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_identity(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/identity/remove", None, 1)


def test_user_remove_identity_throws_client_request_error() -> None:
    """Test removeIdentity endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.remove_identity.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_identity(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/identity/remove", None, 1)


def test_user_remove_identity_throws_server_error() -> None:
    """Test removeIdentity endpoint error response (ServerError) with WireMock"""
    test_id = "user.remove_identity.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_identity(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/identity/remove", None, 1)


def test_user_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "user.update.0"
    client = get_client(test_id)
    client.user.update()
    verify_request_count(test_id, "POST", "/user/update", None, 1)


def test_user_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.update.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.update()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/update", None, 1)


def test_user_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.update.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.update()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/update", None, 1)


def test_user_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.update.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.update()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/update", None, 1)


def test_user_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.update.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.update()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/update", None, 1)


def test_user_update_throws_client_request_error() -> None:
    """Test update endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.update.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.update()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/update", None, 1)


def test_user_update_throws_server_error() -> None:
    """Test update endpoint error response (ServerError) with WireMock"""
    test_id = "user.update.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.update()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/update", None, 1)


def test_user_remove() -> None:
    """Test remove endpoint with WireMock"""
    test_id = "user.remove.0"
    client = get_client(test_id)
    client.user.remove()
    verify_request_count(test_id, "POST", "/user/remove", None, 1)


def test_user_remove_throws_bad_request_error() -> None:
    """Test remove endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.remove.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/remove", None, 1)


def test_user_remove_throws_unauthorized_error() -> None:
    """Test remove endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.remove.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/remove", None, 1)


def test_user_remove_throws_too_many_requests_error() -> None:
    """Test remove endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.remove.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/remove", None, 1)


def test_user_remove_throws_internal_server_error() -> None:
    """Test remove endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.remove.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/remove", None, 1)


def test_user_remove_throws_client_request_error() -> None:
    """Test remove endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.remove.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/remove", None, 1)


def test_user_remove_throws_server_error() -> None:
    """Test remove endpoint error response (ServerError) with WireMock"""
    test_id = "user.remove.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/remove", None, 1)


def test_user_terminate_products() -> None:
    """Test terminateProducts endpoint with WireMock"""
    test_id = "user.terminate_products.0"
    client = get_client(test_id)
    client.user.terminate_products(
        user_id="usr_8c3ZbDBYjaqUXZ",
        reason_code="CONSUMER_ACCOUNT_CLOSED",
        reason_note="User closed account with client.",
    )
    verify_request_count(test_id, "POST", "/user/products/terminate", None, 1)


def test_user_terminate_products_example2() -> None:
    """Test terminateProducts endpoint (example-2 example) with WireMock"""
    test_id = "user.terminate_products.1"
    client = get_client(test_id)
    client.user.terminate_products(
        user_id="usr_8c3ZbDBYjaqUXZ",
        reason_code="CONSUMER_LOAN_PAID_OFF",
        reason_note="Consumer loan has been paid in full.",
    )
    verify_request_count(test_id, "POST", "/user/products/terminate", None, 1)


def test_user_terminate_products_throws_bad_request_error() -> None:
    """Test terminateProducts endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.terminate_products.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.terminate_products(
            user_id="user_id",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/products/terminate", None, 1)


def test_user_terminate_products_throws_unauthorized_error() -> None:
    """Test terminateProducts endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.terminate_products.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.terminate_products(
            user_id="user_id",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/products/terminate", None, 1)


def test_user_terminate_products_throws_too_many_requests_error() -> None:
    """Test terminateProducts endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.terminate_products.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.terminate_products(
            user_id="user_id",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/products/terminate", None, 1)


def test_user_terminate_products_throws_internal_server_error() -> None:
    """Test terminateProducts endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.terminate_products.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.terminate_products(
            user_id="user_id",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/products/terminate", None, 1)


def test_user_terminate_products_throws_client_request_error() -> None:
    """Test terminateProducts endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.terminate_products.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.terminate_products(
            user_id="user_id",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/products/terminate", None, 1)


def test_user_terminate_products_throws_server_error() -> None:
    """Test terminateProducts endpoint error response (ServerError) with WireMock"""
    test_id = "user.terminate_products.7"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.terminate_products(
            user_id="user_id",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/products/terminate", None, 1)


def test_user_get_transfer_limits() -> None:
    """Test getTransferLimits endpoint with WireMock"""
    test_id = "user.get_transfer_limits.0"
    client = get_client(test_id)
    client.user.get_transfer_limits(
        user_id="user_id",
    )
    verify_request_count(test_id, "POST", "/user/transfer/limits/get", None, 1)


def test_user_get_transfer_limits_throws_bad_request_error() -> None:
    """Test getTransferLimits endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.get_transfer_limits.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_transfer_limits(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/transfer/limits/get", None, 1)


def test_user_get_transfer_limits_throws_unauthorized_error() -> None:
    """Test getTransferLimits endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.get_transfer_limits.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_transfer_limits(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/transfer/limits/get", None, 1)


def test_user_get_transfer_limits_throws_too_many_requests_error() -> None:
    """Test getTransferLimits endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.get_transfer_limits.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_transfer_limits(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/transfer/limits/get", None, 1)


def test_user_get_transfer_limits_throws_internal_server_error() -> None:
    """Test getTransferLimits endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.get_transfer_limits.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_transfer_limits(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/transfer/limits/get", None, 1)


def test_user_get_transfer_limits_throws_client_request_error() -> None:
    """Test getTransferLimits endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.get_transfer_limits.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_transfer_limits(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/transfer/limits/get", None, 1)


def test_user_get_transfer_limits_throws_server_error() -> None:
    """Test getTransferLimits endpoint error response (ServerError) with WireMock"""
    test_id = "user.get_transfer_limits.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_transfer_limits(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/transfer/limits/get", None, 1)


def test_user_get_items() -> None:
    """Test getItems endpoint with WireMock"""
    test_id = "user.get_items.0"
    client = get_client(test_id)
    client.user.get_items()
    verify_request_count(test_id, "POST", "/user/items/get", None, 1)


def test_user_get_items_throws_bad_request_error() -> None:
    """Test getItems endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.get_items.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_items()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/items/get", None, 1)


def test_user_get_items_throws_unauthorized_error() -> None:
    """Test getItems endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.get_items.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_items()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/items/get", None, 1)


def test_user_get_items_throws_too_many_requests_error() -> None:
    """Test getItems endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.get_items.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_items()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/items/get", None, 1)


def test_user_get_items_throws_internal_server_error() -> None:
    """Test getItems endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.get_items.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_items()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/items/get", None, 1)


def test_user_get_items_throws_client_request_error() -> None:
    """Test getItems endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.get_items.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_items()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/items/get", None, 1)


def test_user_get_items_throws_server_error() -> None:
    """Test getItems endpoint error response (ServerError) with WireMock"""
    test_id = "user.get_items.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.get_items()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/items/get", None, 1)


def test_user_associate_items() -> None:
    """Test associateItems endpoint with WireMock"""
    test_id = "user.associate_items.0"
    client = get_client(test_id)
    client.user.associate_items(
        user_id="user_id",
        item_ids=["item_ids"],
    )
    verify_request_count(test_id, "POST", "/user/items/associate", None, 1)


def test_user_associate_items_throws_bad_request_error() -> None:
    """Test associateItems endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.associate_items.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.associate_items(
            user_id="user_id",
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/items/associate", None, 1)


def test_user_associate_items_throws_unauthorized_error() -> None:
    """Test associateItems endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.associate_items.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.associate_items(
            user_id="user_id",
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/items/associate", None, 1)


def test_user_associate_items_throws_too_many_requests_error() -> None:
    """Test associateItems endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.associate_items.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.associate_items(
            user_id="user_id",
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/items/associate", None, 1)


def test_user_associate_items_throws_internal_server_error() -> None:
    """Test associateItems endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.associate_items.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.associate_items(
            user_id="user_id",
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/items/associate", None, 1)


def test_user_associate_items_throws_client_request_error() -> None:
    """Test associateItems endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.associate_items.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.associate_items(
            user_id="user_id",
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/items/associate", None, 1)


def test_user_associate_items_throws_server_error() -> None:
    """Test associateItems endpoint error response (ServerError) with WireMock"""
    test_id = "user.associate_items.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.associate_items(
            user_id="user_id",
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/items/associate", None, 1)


def test_user_remove_items() -> None:
    """Test removeItems endpoint with WireMock"""
    test_id = "user.remove_items.0"
    client = get_client(test_id)
    client.user.remove_items(
        item_ids=["item_ids"],
    )
    verify_request_count(test_id, "POST", "/user/items/remove", None, 1)


def test_user_remove_items_throws_bad_request_error() -> None:
    """Test removeItems endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.remove_items.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_items(
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/items/remove", None, 1)


def test_user_remove_items_throws_unauthorized_error() -> None:
    """Test removeItems endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.remove_items.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_items(
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/items/remove", None, 1)


def test_user_remove_items_throws_too_many_requests_error() -> None:
    """Test removeItems endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.remove_items.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_items(
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/items/remove", None, 1)


def test_user_remove_items_throws_internal_server_error() -> None:
    """Test removeItems endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.remove_items.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_items(
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/items/remove", None, 1)


def test_user_remove_items_throws_client_request_error() -> None:
    """Test removeItems endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.remove_items.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_items(
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/items/remove", None, 1)


def test_user_remove_items_throws_server_error() -> None:
    """Test removeItems endpoint error response (ServerError) with WireMock"""
    test_id = "user.remove_items.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_items(
            item_ids=["item_ids", "item_ids"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/items/remove", None, 1)


def test_user_create_third_party_token() -> None:
    """Test createThirdPartyToken endpoint with WireMock"""
    test_id = "user.create_third_party_token.0"
    client = get_client(test_id)
    client.user.create_third_party_token(
        third_party_client_id="third_party_client_id",
    )
    verify_request_count(test_id, "POST", "/user/third_party_token/create", None, 1)


def test_user_create_third_party_token_throws_bad_request_error() -> None:
    """Test createThirdPartyToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.create_third_party_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create_third_party_token(
            third_party_client_id="third_party_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/third_party_token/create", None, 1)


def test_user_create_third_party_token_throws_unauthorized_error() -> None:
    """Test createThirdPartyToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.create_third_party_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create_third_party_token(
            third_party_client_id="third_party_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/third_party_token/create", None, 1)


def test_user_create_third_party_token_throws_too_many_requests_error() -> None:
    """Test createThirdPartyToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.create_third_party_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create_third_party_token(
            third_party_client_id="third_party_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/third_party_token/create", None, 1)


def test_user_create_third_party_token_throws_internal_server_error() -> None:
    """Test createThirdPartyToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.create_third_party_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create_third_party_token(
            third_party_client_id="third_party_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/third_party_token/create", None, 1)


def test_user_create_third_party_token_throws_client_request_error() -> None:
    """Test createThirdPartyToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.create_third_party_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create_third_party_token(
            third_party_client_id="third_party_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/third_party_token/create", None, 1)


def test_user_create_third_party_token_throws_server_error() -> None:
    """Test createThirdPartyToken endpoint error response (ServerError) with WireMock"""
    test_id = "user.create_third_party_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.create_third_party_token(
            third_party_client_id="third_party_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/third_party_token/create", None, 1)


def test_user_remove_third_party_token() -> None:
    """Test removeThirdPartyToken endpoint with WireMock"""
    test_id = "user.remove_third_party_token.0"
    client = get_client(test_id)
    client.user.remove_third_party_token(
        third_party_user_token="third_party_user_token",
    )
    verify_request_count(test_id, "POST", "/user/third_party_token/remove", None, 1)


def test_user_remove_third_party_token_throws_bad_request_error() -> None:
    """Test removeThirdPartyToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "user.remove_third_party_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_third_party_token(
            third_party_user_token="third_party_user_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/third_party_token/remove", None, 1)


def test_user_remove_third_party_token_throws_unauthorized_error() -> None:
    """Test removeThirdPartyToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "user.remove_third_party_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_third_party_token(
            third_party_user_token="third_party_user_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/user/third_party_token/remove", None, 1)


def test_user_remove_third_party_token_throws_too_many_requests_error() -> None:
    """Test removeThirdPartyToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "user.remove_third_party_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_third_party_token(
            third_party_user_token="third_party_user_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/user/third_party_token/remove", None, 1)


def test_user_remove_third_party_token_throws_internal_server_error() -> None:
    """Test removeThirdPartyToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "user.remove_third_party_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_third_party_token(
            third_party_user_token="third_party_user_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/third_party_token/remove", None, 1)


def test_user_remove_third_party_token_throws_client_request_error() -> None:
    """Test removeThirdPartyToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "user.remove_third_party_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_third_party_token(
            third_party_user_token="third_party_user_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/user/third_party_token/remove", None, 1)


def test_user_remove_third_party_token_throws_server_error() -> None:
    """Test removeThirdPartyToken endpoint error response (ServerError) with WireMock"""
    test_id = "user.remove_third_party_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.user.remove_third_party_token(
            third_party_user_token="third_party_user_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/user/third_party_token/remove", None, 1)
