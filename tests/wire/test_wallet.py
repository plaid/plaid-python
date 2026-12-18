import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_wallet_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "wallet.create.0"
    client = get_client(test_id)
    client.wallet.create(
        iso_currency_code="GBP",
    )
    verify_request_count(test_id, "POST", "/wallet/create", None, 1)


def test_wallet_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "wallet.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create(
            iso_currency_code="GBP",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/create", None, 1)


def test_wallet_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "wallet.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create(
            iso_currency_code="GBP",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/wallet/create", None, 1)


def test_wallet_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "wallet.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create(
            iso_currency_code="GBP",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/wallet/create", None, 1)


def test_wallet_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "wallet.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create(
            iso_currency_code="GBP",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/create", None, 1)


def test_wallet_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "wallet.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create(
            iso_currency_code="GBP",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/create", None, 1)


def test_wallet_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "wallet.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create(
            iso_currency_code="GBP",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/create", None, 1)


def test_wallet_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "wallet.get.0"
    client = get_client(test_id)
    client.wallet.get(
        wallet_id="wallet_id",
    )
    verify_request_count(test_id, "POST", "/wallet/get", None, 1)


def test_wallet_get_example2() -> None:
    """Test get endpoint (example-2 example) with WireMock"""
    test_id = "wallet.get.1"
    client = get_client(test_id)
    client.wallet.get(
        wallet_id="wallet_id",
    )
    verify_request_count(test_id, "POST", "/wallet/get", None, 1)


def test_wallet_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "wallet.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/get", None, 1)


def test_wallet_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "wallet.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/wallet/get", None, 1)


def test_wallet_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "wallet.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/wallet/get", None, 1)


def test_wallet_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "wallet.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/get", None, 1)


def test_wallet_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "wallet.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/get", None, 1)


def test_wallet_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "wallet.get.7"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/get", None, 1)


def test_wallet_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "wallet.list_.0"
    client = get_client(test_id)
    client.wallet.list()
    verify_request_count(test_id, "POST", "/wallet/list", None, 1)


def test_wallet_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "wallet.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/list", None, 1)


def test_wallet_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "wallet.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/wallet/list", None, 1)


def test_wallet_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "wallet.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/wallet/list", None, 1)


def test_wallet_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "wallet.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/list", None, 1)


def test_wallet_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "wallet.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/list", None, 1)


def test_wallet_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "wallet.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/list", None, 1)


def test_wallet_execute_transaction() -> None:
    """Test executeTransaction endpoint with WireMock"""
    test_id = "wallet.execute_transaction.0"
    client = get_client(test_id)
    client.wallet.execute_transaction(
        idempotency_key="idempotency_key",
        wallet_id="wallet_id",
        counterparty={"name": "name", "numbers": {}},
        amount={"iso_currency_code": "GBP", "value": 1.1},
        reference="reference",
    )
    verify_request_count(test_id, "POST", "/wallet/transaction/execute", None, 1)


def test_wallet_execute_transaction_throws_bad_request_error() -> None:
    """Test executeTransaction endpoint error response (BadRequestError) with WireMock"""
    test_id = "wallet.execute_transaction.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.execute_transaction(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
            amount={"iso_currency_code": "GBP", "value": 0.01},
            reference="banana",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/transaction/execute", None, 1)


def test_wallet_execute_transaction_throws_unauthorized_error() -> None:
    """Test executeTransaction endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "wallet.execute_transaction.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.execute_transaction(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
            amount={"iso_currency_code": "GBP", "value": 0.01},
            reference="banana",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/wallet/transaction/execute", None, 1)


def test_wallet_execute_transaction_throws_too_many_requests_error() -> None:
    """Test executeTransaction endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "wallet.execute_transaction.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.execute_transaction(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
            amount={"iso_currency_code": "GBP", "value": 0.01},
            reference="banana",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/wallet/transaction/execute", None, 1)


def test_wallet_execute_transaction_throws_internal_server_error() -> None:
    """Test executeTransaction endpoint error response (InternalServerError) with WireMock"""
    test_id = "wallet.execute_transaction.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.execute_transaction(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
            amount={"iso_currency_code": "GBP", "value": 0.01},
            reference="banana",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/transaction/execute", None, 1)


def test_wallet_execute_transaction_throws_client_request_error() -> None:
    """Test executeTransaction endpoint error response (ClientRequestError) with WireMock"""
    test_id = "wallet.execute_transaction.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.execute_transaction(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
            amount={"iso_currency_code": "GBP", "value": 0.01},
            reference="banana",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/transaction/execute", None, 1)


def test_wallet_execute_transaction_throws_server_error() -> None:
    """Test executeTransaction endpoint error response (ServerError) with WireMock"""
    test_id = "wallet.execute_transaction.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.execute_transaction(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
            amount={"iso_currency_code": "GBP", "value": 0.01},
            reference="banana",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/transaction/execute", None, 1)


def test_wallet_get_transaction() -> None:
    """Test getTransaction endpoint with WireMock"""
    test_id = "wallet.get_transaction.0"
    client = get_client(test_id)
    client.wallet.get_transaction(
        transaction_id="transaction_id",
    )
    verify_request_count(test_id, "POST", "/wallet/transaction/get", None, 1)


def test_wallet_get_transaction_example2() -> None:
    """Test getTransaction endpoint (example-2 example) with WireMock"""
    test_id = "wallet.get_transaction.1"
    client = get_client(test_id)
    client.wallet.get_transaction(
        transaction_id="transaction_id",
    )
    verify_request_count(test_id, "POST", "/wallet/transaction/get", None, 1)


def test_wallet_get_transaction_throws_bad_request_error() -> None:
    """Test getTransaction endpoint error response (BadRequestError) with WireMock"""
    test_id = "wallet.get_transaction.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_transaction(
            transaction_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/transaction/get", None, 1)


def test_wallet_get_transaction_throws_unauthorized_error() -> None:
    """Test getTransaction endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "wallet.get_transaction.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_transaction(
            transaction_id="x",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/wallet/transaction/get", None, 1)


def test_wallet_get_transaction_throws_too_many_requests_error() -> None:
    """Test getTransaction endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "wallet.get_transaction.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_transaction(
            transaction_id="x",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/wallet/transaction/get", None, 1)


def test_wallet_get_transaction_throws_internal_server_error() -> None:
    """Test getTransaction endpoint error response (InternalServerError) with WireMock"""
    test_id = "wallet.get_transaction.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_transaction(
            transaction_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/transaction/get", None, 1)


def test_wallet_get_transaction_throws_client_request_error() -> None:
    """Test getTransaction endpoint error response (ClientRequestError) with WireMock"""
    test_id = "wallet.get_transaction.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_transaction(
            transaction_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/transaction/get", None, 1)


def test_wallet_get_transaction_throws_server_error() -> None:
    """Test getTransaction endpoint error response (ServerError) with WireMock"""
    test_id = "wallet.get_transaction.7"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_transaction(
            transaction_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/transaction/get", None, 1)


def test_wallet_list_transactions() -> None:
    """Test listTransactions endpoint with WireMock"""
    test_id = "wallet.list_transactions.0"
    client = get_client(test_id)
    client.wallet.list_transactions(
        wallet_id="wallet_id",
    )
    verify_request_count(test_id, "POST", "/wallet/transaction/list", None, 1)


def test_wallet_list_transactions_throws_bad_request_error() -> None:
    """Test listTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "wallet.list_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list_transactions(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/transaction/list", None, 1)


def test_wallet_list_transactions_throws_unauthorized_error() -> None:
    """Test listTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "wallet.list_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list_transactions(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/wallet/transaction/list", None, 1)


def test_wallet_list_transactions_throws_too_many_requests_error() -> None:
    """Test listTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "wallet.list_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list_transactions(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/wallet/transaction/list", None, 1)


def test_wallet_list_transactions_throws_internal_server_error() -> None:
    """Test listTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "wallet.list_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list_transactions(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/transaction/list", None, 1)


def test_wallet_list_transactions_throws_client_request_error() -> None:
    """Test listTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "wallet.list_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list_transactions(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/transaction/list", None, 1)


def test_wallet_list_transactions_throws_server_error() -> None:
    """Test listTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "wallet.list_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.list_transactions(
            wallet_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/transaction/list", None, 1)


def test_wallet_create_payee_verification() -> None:
    """Test createPayeeVerification endpoint with WireMock"""
    test_id = "wallet.create_payee_verification.0"
    client = get_client(test_id)
    client.wallet.create_payee_verification(
        idempotency_key="idempotency_key",
        wallet_id="wallet_id",
        counterparty={"name": "name", "numbers": {}},
    )
    verify_request_count(test_id, "POST", "/wallet/payee/verification/create", None, 1)


def test_wallet_create_payee_verification_throws_bad_request_error() -> None:
    """Test createPayeeVerification endpoint error response (BadRequestError) with WireMock"""
    test_id = "wallet.create_payee_verification.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create_payee_verification(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/payee/verification/create", None, 1)


def test_wallet_create_payee_verification_throws_unauthorized_error() -> None:
    """Test createPayeeVerification endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "wallet.create_payee_verification.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create_payee_verification(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/wallet/payee/verification/create", None, 1)


def test_wallet_create_payee_verification_throws_too_many_requests_error() -> None:
    """Test createPayeeVerification endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "wallet.create_payee_verification.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create_payee_verification(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/wallet/payee/verification/create", None, 1)


def test_wallet_create_payee_verification_throws_internal_server_error() -> None:
    """Test createPayeeVerification endpoint error response (InternalServerError) with WireMock"""
    test_id = "wallet.create_payee_verification.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create_payee_verification(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/payee/verification/create", None, 1)


def test_wallet_create_payee_verification_throws_client_request_error() -> None:
    """Test createPayeeVerification endpoint error response (ClientRequestError) with WireMock"""
    test_id = "wallet.create_payee_verification.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create_payee_verification(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/payee/verification/create", None, 1)


def test_wallet_create_payee_verification_throws_server_error() -> None:
    """Test createPayeeVerification endpoint error response (ServerError) with WireMock"""
    test_id = "wallet.create_payee_verification.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.create_payee_verification(
            idempotency_key="x",
            wallet_id="x",
            counterparty={"name": "x", "numbers": {}},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/payee/verification/create", None, 1)


def test_wallet_get_payee_verification() -> None:
    """Test getPayeeVerification endpoint with WireMock"""
    test_id = "wallet.get_payee_verification.0"
    client = get_client(test_id)
    client.wallet.get_payee_verification(
        payee_verification_id="payee_verification_id",
    )
    verify_request_count(test_id, "POST", "/wallet/payee/verification/get", None, 1)


def test_wallet_get_payee_verification_throws_bad_request_error() -> None:
    """Test getPayeeVerification endpoint error response (BadRequestError) with WireMock"""
    test_id = "wallet.get_payee_verification.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_payee_verification(
            payee_verification_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/payee/verification/get", None, 1)


def test_wallet_get_payee_verification_throws_unauthorized_error() -> None:
    """Test getPayeeVerification endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "wallet.get_payee_verification.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_payee_verification(
            payee_verification_id="x",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/wallet/payee/verification/get", None, 1)


def test_wallet_get_payee_verification_throws_too_many_requests_error() -> None:
    """Test getPayeeVerification endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "wallet.get_payee_verification.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_payee_verification(
            payee_verification_id="x",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/wallet/payee/verification/get", None, 1)


def test_wallet_get_payee_verification_throws_internal_server_error() -> None:
    """Test getPayeeVerification endpoint error response (InternalServerError) with WireMock"""
    test_id = "wallet.get_payee_verification.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_payee_verification(
            payee_verification_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/payee/verification/get", None, 1)


def test_wallet_get_payee_verification_throws_client_request_error() -> None:
    """Test getPayeeVerification endpoint error response (ClientRequestError) with WireMock"""
    test_id = "wallet.get_payee_verification.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_payee_verification(
            payee_verification_id="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/wallet/payee/verification/get", None, 1)


def test_wallet_get_payee_verification_throws_server_error() -> None:
    """Test getPayeeVerification endpoint error response (ServerError) with WireMock"""
    test_id = "wallet.get_payee_verification.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.wallet.get_payee_verification(
            payee_verification_id="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/wallet/payee/verification/get", None, 1)
