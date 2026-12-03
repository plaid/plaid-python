import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_sandbox_create_transactions() -> None:
    """Test createTransactions endpoint with WireMock"""
    test_id = "sandbox.create_transactions.0"
    client = get_client(test_id)
    client.sandbox.create_transactions(
        access_token="access_token",
        transactions=[
            {
                "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                "date_posted": datetime.date.fromisoformat("2023-01-15"),
                "amount": 1.1,
                "description": "description",
            }
        ],
    )
    verify_request_count(test_id, "POST", "/sandbox/transactions/create", None, 1)


def test_sandbox_create_transactions_throws_bad_request_error() -> None:
    """Test createTransactions endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.create_transactions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transactions(
            access_token="access_token",
            transactions=[
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transactions/create", None, 1)


def test_sandbox_create_transactions_throws_unauthorized_error() -> None:
    """Test createTransactions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.create_transactions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transactions(
            access_token="access_token",
            transactions=[
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
            ],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transactions/create", None, 1)


def test_sandbox_create_transactions_throws_too_many_requests_error() -> None:
    """Test createTransactions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.create_transactions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transactions(
            access_token="access_token",
            transactions=[
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
            ],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transactions/create", None, 1)


def test_sandbox_create_transactions_throws_internal_server_error() -> None:
    """Test createTransactions endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.create_transactions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transactions(
            access_token="access_token",
            transactions=[
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transactions/create", None, 1)


def test_sandbox_create_transactions_throws_client_request_error() -> None:
    """Test createTransactions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.create_transactions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transactions(
            access_token="access_token",
            transactions=[
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transactions/create", None, 1)


def test_sandbox_create_transactions_throws_server_error() -> None:
    """Test createTransactions endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.create_transactions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transactions(
            access_token="access_token",
            transactions=[
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
                {
                    "date_transacted": datetime.date.fromisoformat("2023-01-15"),
                    "date_posted": datetime.date.fromisoformat("2023-01-15"),
                    "amount": 1.1,
                    "description": "description",
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transactions/create", None, 1)


def test_sandbox_create_processor_token() -> None:
    """Test createProcessorToken endpoint with WireMock"""
    test_id = "sandbox.create_processor_token.0"
    client = get_client(test_id)
    client.sandbox.create_processor_token(
        institution_id="institution_id",
    )
    verify_request_count(test_id, "POST", "/sandbox/processor_token/create", None, 1)


def test_sandbox_create_processor_token_throws_bad_request_error() -> None:
    """Test createProcessorToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.create_processor_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_processor_token(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/processor_token/create", None, 1)


def test_sandbox_create_processor_token_throws_unauthorized_error() -> None:
    """Test createProcessorToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.create_processor_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_processor_token(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/processor_token/create", None, 1)


def test_sandbox_create_processor_token_throws_too_many_requests_error() -> None:
    """Test createProcessorToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.create_processor_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_processor_token(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/processor_token/create", None, 1)


def test_sandbox_create_processor_token_throws_internal_server_error() -> None:
    """Test createProcessorToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.create_processor_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_processor_token(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/processor_token/create", None, 1)


def test_sandbox_create_processor_token_throws_client_request_error() -> None:
    """Test createProcessorToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.create_processor_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_processor_token(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/processor_token/create", None, 1)


def test_sandbox_create_processor_token_throws_server_error() -> None:
    """Test createProcessorToken endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.create_processor_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_processor_token(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/processor_token/create", None, 1)


def test_sandbox_create_public_token() -> None:
    """Test createPublicToken endpoint with WireMock"""
    test_id = "sandbox.create_public_token.0"
    client = get_client(test_id)
    client.sandbox.create_public_token(
        institution_id="institution_id",
        initial_products=["assets"],
    )
    verify_request_count(test_id, "POST", "/sandbox/public_token/create", None, 1)


def test_sandbox_create_public_token_throws_bad_request_error() -> None:
    """Test createPublicToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.create_public_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_public_token(
            institution_id="institution_id",
            initial_products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/public_token/create", None, 1)


def test_sandbox_create_public_token_throws_unauthorized_error() -> None:
    """Test createPublicToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.create_public_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_public_token(
            institution_id="institution_id",
            initial_products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/public_token/create", None, 1)


def test_sandbox_create_public_token_throws_too_many_requests_error() -> None:
    """Test createPublicToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.create_public_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_public_token(
            institution_id="institution_id",
            initial_products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/public_token/create", None, 1)


def test_sandbox_create_public_token_throws_internal_server_error() -> None:
    """Test createPublicToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.create_public_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_public_token(
            institution_id="institution_id",
            initial_products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/public_token/create", None, 1)


def test_sandbox_create_public_token_throws_client_request_error() -> None:
    """Test createPublicToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.create_public_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_public_token(
            institution_id="institution_id",
            initial_products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/public_token/create", None, 1)


def test_sandbox_create_public_token_throws_server_error() -> None:
    """Test createPublicToken endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.create_public_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_public_token(
            institution_id="institution_id",
            initial_products=["assets", "assets"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/public_token/create", None, 1)


def test_sandbox_fire_item_webhook() -> None:
    """Test fireItemWebhook endpoint with WireMock"""
    test_id = "sandbox.fire_item_webhook.0"
    client = get_client(test_id)
    client.sandbox.fire_item_webhook(
        access_token="access_token",
        webhook_code="DEFAULT_UPDATE",
    )
    verify_request_count(test_id, "POST", "/sandbox/item/fire_webhook", None, 1)


def test_sandbox_fire_item_webhook_throws_bad_request_error() -> None:
    """Test fireItemWebhook endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.fire_item_webhook.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_item_webhook(
            access_token="access_token",
            webhook_code="DEFAULT_UPDATE",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/item/fire_webhook", None, 1)


def test_sandbox_fire_item_webhook_throws_unauthorized_error() -> None:
    """Test fireItemWebhook endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.fire_item_webhook.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_item_webhook(
            access_token="access_token",
            webhook_code="DEFAULT_UPDATE",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/item/fire_webhook", None, 1)


def test_sandbox_fire_item_webhook_throws_too_many_requests_error() -> None:
    """Test fireItemWebhook endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.fire_item_webhook.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_item_webhook(
            access_token="access_token",
            webhook_code="DEFAULT_UPDATE",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/item/fire_webhook", None, 1)


def test_sandbox_fire_item_webhook_throws_internal_server_error() -> None:
    """Test fireItemWebhook endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.fire_item_webhook.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_item_webhook(
            access_token="access_token",
            webhook_code="DEFAULT_UPDATE",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/item/fire_webhook", None, 1)


def test_sandbox_fire_item_webhook_throws_client_request_error() -> None:
    """Test fireItemWebhook endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.fire_item_webhook.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_item_webhook(
            access_token="access_token",
            webhook_code="DEFAULT_UPDATE",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/item/fire_webhook", None, 1)


def test_sandbox_fire_item_webhook_throws_server_error() -> None:
    """Test fireItemWebhook endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.fire_item_webhook.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_item_webhook(
            access_token="access_token",
            webhook_code="DEFAULT_UPDATE",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/item/fire_webhook", None, 1)


def test_sandbox_fire_user_webhook() -> None:
    """Test fireUserWebhook endpoint with WireMock"""
    test_id = "sandbox.fire_user_webhook.0"
    client = get_client(test_id)
    client.sandbox.fire_user_webhook(
        webhook_type="CHECK_REPORT",
        webhook_code="USER_CHECK_REPORT_READY",
        webhook="webhook",
    )
    verify_request_count(test_id, "POST", "/sandbox/user/fire_webhook", None, 1)


def test_sandbox_fire_user_webhook_throws_bad_request_error() -> None:
    """Test fireUserWebhook endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.fire_user_webhook.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_user_webhook(
            webhook_type="CHECK_REPORT",
            webhook_code="USER_CHECK_REPORT_READY",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/user/fire_webhook", None, 1)


def test_sandbox_fire_user_webhook_throws_unauthorized_error() -> None:
    """Test fireUserWebhook endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.fire_user_webhook.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_user_webhook(
            webhook_type="CHECK_REPORT",
            webhook_code="USER_CHECK_REPORT_READY",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/user/fire_webhook", None, 1)


def test_sandbox_fire_user_webhook_throws_too_many_requests_error() -> None:
    """Test fireUserWebhook endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.fire_user_webhook.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_user_webhook(
            webhook_type="CHECK_REPORT",
            webhook_code="USER_CHECK_REPORT_READY",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/user/fire_webhook", None, 1)


def test_sandbox_fire_user_webhook_throws_internal_server_error() -> None:
    """Test fireUserWebhook endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.fire_user_webhook.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_user_webhook(
            webhook_type="CHECK_REPORT",
            webhook_code="USER_CHECK_REPORT_READY",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/user/fire_webhook", None, 1)


def test_sandbox_fire_user_webhook_throws_client_request_error() -> None:
    """Test fireUserWebhook endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.fire_user_webhook.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_user_webhook(
            webhook_type="CHECK_REPORT",
            webhook_code="USER_CHECK_REPORT_READY",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/user/fire_webhook", None, 1)


def test_sandbox_fire_user_webhook_throws_server_error() -> None:
    """Test fireUserWebhook endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.fire_user_webhook.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_user_webhook(
            webhook_type="CHECK_REPORT",
            webhook_code="USER_CHECK_REPORT_READY",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/user/fire_webhook", None, 1)


def test_sandbox_reset_item_login() -> None:
    """Test resetItemLogin endpoint with WireMock"""
    test_id = "sandbox.reset_item_login.0"
    client = get_client(test_id)
    client.sandbox.reset_item_login(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/sandbox/item/reset_login", None, 1)


def test_sandbox_reset_item_login_throws_bad_request_error() -> None:
    """Test resetItemLogin endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.reset_item_login.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_item_login(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/item/reset_login", None, 1)


def test_sandbox_reset_item_login_throws_unauthorized_error() -> None:
    """Test resetItemLogin endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.reset_item_login.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_item_login(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/item/reset_login", None, 1)


def test_sandbox_reset_item_login_throws_too_many_requests_error() -> None:
    """Test resetItemLogin endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.reset_item_login.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_item_login(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/item/reset_login", None, 1)


def test_sandbox_reset_item_login_throws_internal_server_error() -> None:
    """Test resetItemLogin endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.reset_item_login.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_item_login(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/item/reset_login", None, 1)


def test_sandbox_reset_item_login_throws_client_request_error() -> None:
    """Test resetItemLogin endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.reset_item_login.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_item_login(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/item/reset_login", None, 1)


def test_sandbox_reset_item_login_throws_server_error() -> None:
    """Test resetItemLogin endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.reset_item_login.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_item_login(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/item/reset_login", None, 1)


def test_sandbox_seed_item_application() -> None:
    """Test seedItemApplication endpoint with WireMock"""
    test_id = "sandbox.seed_item_application.0"
    client = get_client(test_id)
    client.sandbox.seed_item_application(
        access_token="access_token",
        application_id="application_id",
    )
    verify_request_count(test_id, "POST", "/sandbox/item/application/seed", None, 1)


def test_sandbox_seed_item_application_throws_bad_request_error() -> None:
    """Test seedItemApplication endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.seed_item_application.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_item_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/item/application/seed", None, 1)


def test_sandbox_seed_item_application_throws_unauthorized_error() -> None:
    """Test seedItemApplication endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.seed_item_application.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_item_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/item/application/seed", None, 1)


def test_sandbox_seed_item_application_throws_too_many_requests_error() -> None:
    """Test seedItemApplication endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.seed_item_application.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_item_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/item/application/seed", None, 1)


def test_sandbox_seed_item_application_throws_internal_server_error() -> None:
    """Test seedItemApplication endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.seed_item_application.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_item_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/item/application/seed", None, 1)


def test_sandbox_seed_item_application_throws_client_request_error() -> None:
    """Test seedItemApplication endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.seed_item_application.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_item_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/item/application/seed", None, 1)


def test_sandbox_seed_item_application_throws_server_error() -> None:
    """Test seedItemApplication endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.seed_item_application.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_item_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/item/application/seed", None, 1)


def test_sandbox_seed_fdx_consent() -> None:
    """Test seedFdxConsent endpoint with WireMock"""
    test_id = "sandbox.seed_fdx_consent.0"
    client = get_client(test_id)
    client.sandbox.seed_fdx_consent(
        customer_id="customer_id",
        application_id="application_id",
    )
    verify_request_count(test_id, "POST", "/sandbox/fdx/consent/seed", None, 1)


def test_sandbox_seed_fdx_consent_throws_bad_request_error() -> None:
    """Test seedFdxConsent endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.seed_fdx_consent.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_fdx_consent(
            customer_id="customer_id",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/fdx/consent/seed", None, 1)


def test_sandbox_seed_fdx_consent_throws_unauthorized_error() -> None:
    """Test seedFdxConsent endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.seed_fdx_consent.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_fdx_consent(
            customer_id="customer_id",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/fdx/consent/seed", None, 1)


def test_sandbox_seed_fdx_consent_throws_too_many_requests_error() -> None:
    """Test seedFdxConsent endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.seed_fdx_consent.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_fdx_consent(
            customer_id="customer_id",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/fdx/consent/seed", None, 1)


def test_sandbox_seed_fdx_consent_throws_internal_server_error() -> None:
    """Test seedFdxConsent endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.seed_fdx_consent.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_fdx_consent(
            customer_id="customer_id",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/fdx/consent/seed", None, 1)


def test_sandbox_seed_fdx_consent_throws_client_request_error() -> None:
    """Test seedFdxConsent endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.seed_fdx_consent.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_fdx_consent(
            customer_id="customer_id",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/fdx/consent/seed", None, 1)


def test_sandbox_seed_fdx_consent_throws_server_error() -> None:
    """Test seedFdxConsent endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.seed_fdx_consent.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.seed_fdx_consent(
            customer_id="customer_id",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/fdx/consent/seed", None, 1)


def test_sandbox_set_item_verification_status() -> None:
    """Test setItemVerificationStatus endpoint with WireMock"""
    test_id = "sandbox.set_item_verification_status.0"
    client = get_client(test_id)
    client.sandbox.set_item_verification_status(
        access_token="access_token",
        account_id="account_id",
        verification_status="automatically_verified",
    )
    verify_request_count(test_id, "POST", "/sandbox/item/set_verification_status", None, 1)


def test_sandbox_set_item_verification_status_throws_bad_request_error() -> None:
    """Test setItemVerificationStatus endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.set_item_verification_status.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.set_item_verification_status(
            access_token="access_token",
            account_id="account_id",
            verification_status="automatically_verified",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/item/set_verification_status", None, 1)


def test_sandbox_set_item_verification_status_throws_unauthorized_error() -> None:
    """Test setItemVerificationStatus endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.set_item_verification_status.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.set_item_verification_status(
            access_token="access_token",
            account_id="account_id",
            verification_status="automatically_verified",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/item/set_verification_status", None, 1)


def test_sandbox_set_item_verification_status_throws_too_many_requests_error() -> None:
    """Test setItemVerificationStatus endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.set_item_verification_status.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.set_item_verification_status(
            access_token="access_token",
            account_id="account_id",
            verification_status="automatically_verified",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/item/set_verification_status", None, 1)


def test_sandbox_set_item_verification_status_throws_internal_server_error() -> None:
    """Test setItemVerificationStatus endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.set_item_verification_status.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.set_item_verification_status(
            access_token="access_token",
            account_id="account_id",
            verification_status="automatically_verified",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/item/set_verification_status", None, 1)


def test_sandbox_set_item_verification_status_throws_client_request_error() -> None:
    """Test setItemVerificationStatus endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.set_item_verification_status.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.set_item_verification_status(
            access_token="access_token",
            account_id="account_id",
            verification_status="automatically_verified",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/item/set_verification_status", None, 1)


def test_sandbox_set_item_verification_status_throws_server_error() -> None:
    """Test setItemVerificationStatus endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.set_item_verification_status.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.set_item_verification_status(
            access_token="access_token",
            account_id="account_id",
            verification_status="automatically_verified",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/item/set_verification_status", None, 1)


def test_sandbox_reset_user_login() -> None:
    """Test resetUserLogin endpoint with WireMock"""
    test_id = "sandbox.reset_user_login.0"
    client = get_client(test_id)
    client.sandbox.reset_user_login()
    verify_request_count(test_id, "POST", "/sandbox/user/reset_login", None, 1)


def test_sandbox_reset_user_login_throws_bad_request_error() -> None:
    """Test resetUserLogin endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.reset_user_login.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_user_login()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/user/reset_login", None, 1)


def test_sandbox_reset_user_login_throws_unauthorized_error() -> None:
    """Test resetUserLogin endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.reset_user_login.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_user_login()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/user/reset_login", None, 1)


def test_sandbox_reset_user_login_throws_too_many_requests_error() -> None:
    """Test resetUserLogin endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.reset_user_login.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_user_login()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/user/reset_login", None, 1)


def test_sandbox_reset_user_login_throws_internal_server_error() -> None:
    """Test resetUserLogin endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.reset_user_login.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_user_login()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/user/reset_login", None, 1)


def test_sandbox_reset_user_login_throws_client_request_error() -> None:
    """Test resetUserLogin endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.reset_user_login.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_user_login()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/user/reset_login", None, 1)


def test_sandbox_reset_user_login_throws_server_error() -> None:
    """Test resetUserLogin endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.reset_user_login.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_user_login()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/user/reset_login", None, 1)


def test_sandbox_simulate_bank_transfer() -> None:
    """Test simulateBankTransfer endpoint with WireMock"""
    test_id = "sandbox.simulate_bank_transfer.0"
    client = get_client(test_id)
    client.sandbox.simulate_bank_transfer(
        bank_transfer_id="bank_transfer_id",
        event_type="event_type",
    )
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/simulate", None, 1)


def test_sandbox_simulate_bank_transfer_throws_bad_request_error() -> None:
    """Test simulateBankTransfer endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.simulate_bank_transfer.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_bank_transfer(
            bank_transfer_id="bank_transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/simulate", None, 1)


def test_sandbox_simulate_bank_transfer_throws_unauthorized_error() -> None:
    """Test simulateBankTransfer endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.simulate_bank_transfer.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_bank_transfer(
            bank_transfer_id="bank_transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/simulate", None, 1)


def test_sandbox_simulate_bank_transfer_throws_too_many_requests_error() -> None:
    """Test simulateBankTransfer endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.simulate_bank_transfer.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_bank_transfer(
            bank_transfer_id="bank_transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/simulate", None, 1)


def test_sandbox_simulate_bank_transfer_throws_internal_server_error() -> None:
    """Test simulateBankTransfer endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.simulate_bank_transfer.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_bank_transfer(
            bank_transfer_id="bank_transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/simulate", None, 1)


def test_sandbox_simulate_bank_transfer_throws_client_request_error() -> None:
    """Test simulateBankTransfer endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.simulate_bank_transfer.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_bank_transfer(
            bank_transfer_id="bank_transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/simulate", None, 1)


def test_sandbox_simulate_bank_transfer_throws_server_error() -> None:
    """Test simulateBankTransfer endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.simulate_bank_transfer.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_bank_transfer(
            bank_transfer_id="bank_transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/simulate", None, 1)


def test_sandbox_simulate_transfer_sweep() -> None:
    """Test simulateTransferSweep endpoint with WireMock"""
    test_id = "sandbox.simulate_transfer_sweep.0"
    client = get_client(test_id)
    client.sandbox.simulate_transfer_sweep()
    verify_request_count(test_id, "POST", "/sandbox/transfer/sweep/simulate", None, 1)


def test_sandbox_simulate_transfer_sweep_throws_bad_request_error() -> None:
    """Test simulateTransferSweep endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_sweep.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_sweep()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/sweep/simulate", None, 1)


def test_sandbox_simulate_transfer_sweep_throws_unauthorized_error() -> None:
    """Test simulateTransferSweep endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.simulate_transfer_sweep.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_sweep()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/sweep/simulate", None, 1)


def test_sandbox_simulate_transfer_sweep_throws_too_many_requests_error() -> None:
    """Test simulateTransferSweep endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.simulate_transfer_sweep.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_sweep()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/sweep/simulate", None, 1)


def test_sandbox_simulate_transfer_sweep_throws_internal_server_error() -> None:
    """Test simulateTransferSweep endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_sweep.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_sweep()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/sweep/simulate", None, 1)


def test_sandbox_simulate_transfer_sweep_throws_client_request_error() -> None:
    """Test simulateTransferSweep endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_sweep.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_sweep()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/sweep/simulate", None, 1)


def test_sandbox_simulate_transfer_sweep_throws_server_error() -> None:
    """Test simulateTransferSweep endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_sweep.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_sweep()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/sweep/simulate", None, 1)


def test_sandbox_simulate_transfer() -> None:
    """Test simulateTransfer endpoint with WireMock"""
    test_id = "sandbox.simulate_transfer.0"
    client = get_client(test_id)
    client.sandbox.simulate_transfer(
        transfer_id="transfer_id",
        event_type="event_type",
    )
    verify_request_count(test_id, "POST", "/sandbox/transfer/simulate", None, 1)


def test_sandbox_simulate_transfer_throws_bad_request_error() -> None:
    """Test simulateTransfer endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer(
            transfer_id="transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/simulate", None, 1)


def test_sandbox_simulate_transfer_throws_unauthorized_error() -> None:
    """Test simulateTransfer endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.simulate_transfer.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer(
            transfer_id="transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/simulate", None, 1)


def test_sandbox_simulate_transfer_throws_too_many_requests_error() -> None:
    """Test simulateTransfer endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.simulate_transfer.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer(
            transfer_id="transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/simulate", None, 1)


def test_sandbox_simulate_transfer_throws_internal_server_error() -> None:
    """Test simulateTransfer endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer(
            transfer_id="transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/simulate", None, 1)


def test_sandbox_simulate_transfer_throws_client_request_error() -> None:
    """Test simulateTransfer endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer(
            transfer_id="transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/simulate", None, 1)


def test_sandbox_simulate_transfer_throws_server_error() -> None:
    """Test simulateTransfer endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer(
            transfer_id="transfer_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/simulate", None, 1)


def test_sandbox_simulate_transfer_refund() -> None:
    """Test simulateTransferRefund endpoint with WireMock"""
    test_id = "sandbox.simulate_transfer_refund.0"
    client = get_client(test_id)
    client.sandbox.simulate_transfer_refund(
        refund_id="refund_id",
        event_type="event_type",
    )
    verify_request_count(test_id, "POST", "/sandbox/transfer/refund/simulate", None, 1)


def test_sandbox_simulate_transfer_refund_throws_bad_request_error() -> None:
    """Test simulateTransferRefund endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_refund.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_refund(
            refund_id="refund_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/refund/simulate", None, 1)


def test_sandbox_simulate_transfer_refund_throws_unauthorized_error() -> None:
    """Test simulateTransferRefund endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.simulate_transfer_refund.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_refund(
            refund_id="refund_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/refund/simulate", None, 1)


def test_sandbox_simulate_transfer_refund_throws_too_many_requests_error() -> None:
    """Test simulateTransferRefund endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.simulate_transfer_refund.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_refund(
            refund_id="refund_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/refund/simulate", None, 1)


def test_sandbox_simulate_transfer_refund_throws_internal_server_error() -> None:
    """Test simulateTransferRefund endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_refund.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_refund(
            refund_id="refund_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/refund/simulate", None, 1)


def test_sandbox_simulate_transfer_refund_throws_client_request_error() -> None:
    """Test simulateTransferRefund endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_refund.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_refund(
            refund_id="refund_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/refund/simulate", None, 1)


def test_sandbox_simulate_transfer_refund_throws_server_error() -> None:
    """Test simulateTransferRefund endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_refund.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_refund(
            refund_id="refund_id",
            event_type="event_type",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/refund/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_available() -> None:
    """Test simulateTransferLedgerAvailable endpoint with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_available.0"
    client = get_client(test_id)
    client.sandbox.simulate_transfer_ledger_available()
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/simulate_available", None, 1)


def test_sandbox_simulate_transfer_ledger_available_throws_bad_request_error() -> None:
    """Test simulateTransferLedgerAvailable endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_available.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_available()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/simulate_available", None, 1)


def test_sandbox_simulate_transfer_ledger_available_throws_unauthorized_error() -> None:
    """Test simulateTransferLedgerAvailable endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_available.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_available()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/simulate_available", None, 1)


def test_sandbox_simulate_transfer_ledger_available_throws_too_many_requests_error() -> None:
    """Test simulateTransferLedgerAvailable endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_available.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_available()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/simulate_available", None, 1)


def test_sandbox_simulate_transfer_ledger_available_throws_internal_server_error() -> None:
    """Test simulateTransferLedgerAvailable endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_available.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_available()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/simulate_available", None, 1)


def test_sandbox_simulate_transfer_ledger_available_throws_client_request_error() -> None:
    """Test simulateTransferLedgerAvailable endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_available.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_available()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/simulate_available", None, 1)


def test_sandbox_simulate_transfer_ledger_available_throws_server_error() -> None:
    """Test simulateTransferLedgerAvailable endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_available.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_available()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/simulate_available", None, 1)


def test_sandbox_simulate_transfer_ledger_deposit() -> None:
    """Test simulateTransferLedgerDeposit endpoint with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_deposit.0"
    client = get_client(test_id)
    client.sandbox.simulate_transfer_ledger_deposit(
        sweep_id="sweep_id",
        event_type="sweep.posted",
    )
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/deposit/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_deposit_throws_bad_request_error() -> None:
    """Test simulateTransferLedgerDeposit endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_deposit.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_deposit(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/deposit/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_deposit_throws_unauthorized_error() -> None:
    """Test simulateTransferLedgerDeposit endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_deposit.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_deposit(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/deposit/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_deposit_throws_too_many_requests_error() -> None:
    """Test simulateTransferLedgerDeposit endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_deposit.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_deposit(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/deposit/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_deposit_throws_internal_server_error() -> None:
    """Test simulateTransferLedgerDeposit endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_deposit.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_deposit(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/deposit/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_deposit_throws_client_request_error() -> None:
    """Test simulateTransferLedgerDeposit endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_deposit.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_deposit(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/deposit/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_deposit_throws_server_error() -> None:
    """Test simulateTransferLedgerDeposit endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_deposit.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_deposit(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/deposit/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_withdraw() -> None:
    """Test simulateTransferLedgerWithdraw endpoint with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_withdraw.0"
    client = get_client(test_id)
    client.sandbox.simulate_transfer_ledger_withdraw(
        sweep_id="sweep_id",
        event_type="sweep.posted",
    )
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/withdraw/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_withdraw_throws_bad_request_error() -> None:
    """Test simulateTransferLedgerWithdraw endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_withdraw.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_withdraw(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/withdraw/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_withdraw_throws_unauthorized_error() -> None:
    """Test simulateTransferLedgerWithdraw endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_withdraw.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_withdraw(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/withdraw/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_withdraw_throws_too_many_requests_error() -> None:
    """Test simulateTransferLedgerWithdraw endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_withdraw.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_withdraw(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/withdraw/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_withdraw_throws_internal_server_error() -> None:
    """Test simulateTransferLedgerWithdraw endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_withdraw.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_withdraw(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/withdraw/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_withdraw_throws_client_request_error() -> None:
    """Test simulateTransferLedgerWithdraw endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_withdraw.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_withdraw(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/withdraw/simulate", None, 1)


def test_sandbox_simulate_transfer_ledger_withdraw_throws_server_error() -> None:
    """Test simulateTransferLedgerWithdraw endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.simulate_transfer_ledger_withdraw.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_transfer_ledger_withdraw(
            sweep_id="sweep_id",
            event_type="sweep.posted",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/ledger/withdraw/simulate", None, 1)


def test_sandbox_fire_transfer_webhook() -> None:
    """Test fireTransferWebhook endpoint with WireMock"""
    test_id = "sandbox.fire_transfer_webhook.0"
    client = get_client(test_id)
    client.sandbox.fire_transfer_webhook(
        webhook="webhook",
    )
    verify_request_count(test_id, "POST", "/sandbox/transfer/fire_webhook", None, 1)


def test_sandbox_fire_transfer_webhook_throws_bad_request_error() -> None:
    """Test fireTransferWebhook endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.fire_transfer_webhook.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/fire_webhook", None, 1)


def test_sandbox_fire_transfer_webhook_throws_unauthorized_error() -> None:
    """Test fireTransferWebhook endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.fire_transfer_webhook.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/fire_webhook", None, 1)


def test_sandbox_fire_transfer_webhook_throws_too_many_requests_error() -> None:
    """Test fireTransferWebhook endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.fire_transfer_webhook.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/fire_webhook", None, 1)


def test_sandbox_fire_transfer_webhook_throws_internal_server_error() -> None:
    """Test fireTransferWebhook endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.fire_transfer_webhook.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/fire_webhook", None, 1)


def test_sandbox_fire_transfer_webhook_throws_client_request_error() -> None:
    """Test fireTransferWebhook endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.fire_transfer_webhook.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/fire_webhook", None, 1)


def test_sandbox_fire_transfer_webhook_throws_server_error() -> None:
    """Test fireTransferWebhook endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.fire_transfer_webhook.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/fire_webhook", None, 1)


def test_sandbox_create_transfer_test_clock() -> None:
    """Test createTransferTestClock endpoint with WireMock"""
    test_id = "sandbox.create_transfer_test_clock.0"
    client = get_client(test_id)
    client.sandbox.create_transfer_test_clock()
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/create", None, 1)


def test_sandbox_create_transfer_test_clock_throws_bad_request_error() -> None:
    """Test createTransferTestClock endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.create_transfer_test_clock.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transfer_test_clock()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/create", None, 1)


def test_sandbox_create_transfer_test_clock_throws_unauthorized_error() -> None:
    """Test createTransferTestClock endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.create_transfer_test_clock.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transfer_test_clock()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/create", None, 1)


def test_sandbox_create_transfer_test_clock_throws_too_many_requests_error() -> None:
    """Test createTransferTestClock endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.create_transfer_test_clock.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transfer_test_clock()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/create", None, 1)


def test_sandbox_create_transfer_test_clock_throws_internal_server_error() -> None:
    """Test createTransferTestClock endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.create_transfer_test_clock.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transfer_test_clock()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/create", None, 1)


def test_sandbox_create_transfer_test_clock_throws_client_request_error() -> None:
    """Test createTransferTestClock endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.create_transfer_test_clock.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transfer_test_clock()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/create", None, 1)


def test_sandbox_create_transfer_test_clock_throws_server_error() -> None:
    """Test createTransferTestClock endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.create_transfer_test_clock.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.create_transfer_test_clock()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/create", None, 1)


def test_sandbox_advance_transfer_test_clock() -> None:
    """Test advanceTransferTestClock endpoint with WireMock"""
    test_id = "sandbox.advance_transfer_test_clock.0"
    client = get_client(test_id)
    client.sandbox.advance_transfer_test_clock(
        test_clock_id="test_clock_id",
        new_virtual_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    )
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/advance", None, 1)


def test_sandbox_advance_transfer_test_clock_throws_bad_request_error() -> None:
    """Test advanceTransferTestClock endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.advance_transfer_test_clock.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.advance_transfer_test_clock(
            test_clock_id="test_clock_id",
            new_virtual_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/advance", None, 1)


def test_sandbox_advance_transfer_test_clock_throws_unauthorized_error() -> None:
    """Test advanceTransferTestClock endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.advance_transfer_test_clock.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.advance_transfer_test_clock(
            test_clock_id="test_clock_id",
            new_virtual_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/advance", None, 1)


def test_sandbox_advance_transfer_test_clock_throws_too_many_requests_error() -> None:
    """Test advanceTransferTestClock endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.advance_transfer_test_clock.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.advance_transfer_test_clock(
            test_clock_id="test_clock_id",
            new_virtual_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/advance", None, 1)


def test_sandbox_advance_transfer_test_clock_throws_internal_server_error() -> None:
    """Test advanceTransferTestClock endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.advance_transfer_test_clock.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.advance_transfer_test_clock(
            test_clock_id="test_clock_id",
            new_virtual_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/advance", None, 1)


def test_sandbox_advance_transfer_test_clock_throws_client_request_error() -> None:
    """Test advanceTransferTestClock endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.advance_transfer_test_clock.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.advance_transfer_test_clock(
            test_clock_id="test_clock_id",
            new_virtual_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/advance", None, 1)


def test_sandbox_advance_transfer_test_clock_throws_server_error() -> None:
    """Test advanceTransferTestClock endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.advance_transfer_test_clock.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.advance_transfer_test_clock(
            test_clock_id="test_clock_id",
            new_virtual_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/advance", None, 1)


def test_sandbox_get_transfer_test_clock() -> None:
    """Test getTransferTestClock endpoint with WireMock"""
    test_id = "sandbox.get_transfer_test_clock.0"
    client = get_client(test_id)
    client.sandbox.get_transfer_test_clock(
        test_clock_id="test_clock_id",
    )
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/get", None, 1)


def test_sandbox_get_transfer_test_clock_throws_bad_request_error() -> None:
    """Test getTransferTestClock endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.get_transfer_test_clock.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.get_transfer_test_clock(
            test_clock_id="test_clock_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/get", None, 1)


def test_sandbox_get_transfer_test_clock_throws_unauthorized_error() -> None:
    """Test getTransferTestClock endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.get_transfer_test_clock.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.get_transfer_test_clock(
            test_clock_id="test_clock_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/get", None, 1)


def test_sandbox_get_transfer_test_clock_throws_too_many_requests_error() -> None:
    """Test getTransferTestClock endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.get_transfer_test_clock.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.get_transfer_test_clock(
            test_clock_id="test_clock_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/get", None, 1)


def test_sandbox_get_transfer_test_clock_throws_internal_server_error() -> None:
    """Test getTransferTestClock endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.get_transfer_test_clock.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.get_transfer_test_clock(
            test_clock_id="test_clock_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/get", None, 1)


def test_sandbox_get_transfer_test_clock_throws_client_request_error() -> None:
    """Test getTransferTestClock endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.get_transfer_test_clock.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.get_transfer_test_clock(
            test_clock_id="test_clock_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/get", None, 1)


def test_sandbox_get_transfer_test_clock_throws_server_error() -> None:
    """Test getTransferTestClock endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.get_transfer_test_clock.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.get_transfer_test_clock(
            test_clock_id="test_clock_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/get", None, 1)


def test_sandbox_list_transfer_test_clocks() -> None:
    """Test listTransferTestClocks endpoint with WireMock"""
    test_id = "sandbox.list_transfer_test_clocks.0"
    client = get_client(test_id)
    client.sandbox.list_transfer_test_clocks()
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/list", None, 1)


def test_sandbox_list_transfer_test_clocks_throws_bad_request_error() -> None:
    """Test listTransferTestClocks endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.list_transfer_test_clocks.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.list_transfer_test_clocks()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/list", None, 1)


def test_sandbox_list_transfer_test_clocks_throws_unauthorized_error() -> None:
    """Test listTransferTestClocks endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.list_transfer_test_clocks.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.list_transfer_test_clocks()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/list", None, 1)


def test_sandbox_list_transfer_test_clocks_throws_too_many_requests_error() -> None:
    """Test listTransferTestClocks endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.list_transfer_test_clocks.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.list_transfer_test_clocks()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/list", None, 1)


def test_sandbox_list_transfer_test_clocks_throws_internal_server_error() -> None:
    """Test listTransferTestClocks endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.list_transfer_test_clocks.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.list_transfer_test_clocks()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/list", None, 1)


def test_sandbox_list_transfer_test_clocks_throws_client_request_error() -> None:
    """Test listTransferTestClocks endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.list_transfer_test_clocks.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.list_transfer_test_clocks()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/list", None, 1)


def test_sandbox_list_transfer_test_clocks_throws_server_error() -> None:
    """Test listTransferTestClocks endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.list_transfer_test_clocks.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.list_transfer_test_clocks()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/transfer/test_clock/list", None, 1)


def test_sandbox_reset_payment_profile_login() -> None:
    """Test resetPaymentProfileLogin endpoint with WireMock"""
    test_id = "sandbox.reset_payment_profile_login.0"
    client = get_client(test_id)
    client.sandbox.reset_payment_profile_login(
        payment_profile_token="payment_profile_token",
    )
    verify_request_count(test_id, "POST", "/sandbox/payment_profile/reset_login", None, 1)


def test_sandbox_reset_payment_profile_login_throws_bad_request_error() -> None:
    """Test resetPaymentProfileLogin endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.reset_payment_profile_login.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_payment_profile_login(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/payment_profile/reset_login", None, 1)


def test_sandbox_reset_payment_profile_login_throws_unauthorized_error() -> None:
    """Test resetPaymentProfileLogin endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.reset_payment_profile_login.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_payment_profile_login(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/payment_profile/reset_login", None, 1)


def test_sandbox_reset_payment_profile_login_throws_too_many_requests_error() -> None:
    """Test resetPaymentProfileLogin endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.reset_payment_profile_login.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_payment_profile_login(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/payment_profile/reset_login", None, 1)


def test_sandbox_reset_payment_profile_login_throws_internal_server_error() -> None:
    """Test resetPaymentProfileLogin endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.reset_payment_profile_login.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_payment_profile_login(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/payment_profile/reset_login", None, 1)


def test_sandbox_reset_payment_profile_login_throws_client_request_error() -> None:
    """Test resetPaymentProfileLogin endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.reset_payment_profile_login.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_payment_profile_login(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/payment_profile/reset_login", None, 1)


def test_sandbox_reset_payment_profile_login_throws_server_error() -> None:
    """Test resetPaymentProfileLogin endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.reset_payment_profile_login.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.reset_payment_profile_login(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/payment_profile/reset_login", None, 1)


def test_sandbox_simulate_payment() -> None:
    """Test simulatePayment endpoint with WireMock"""
    test_id = "sandbox.simulate_payment.0"
    client = get_client(test_id)
    client.sandbox.simulate_payment(
        payment_id="payment_id",
        webhook="webhook",
        status="status",
    )
    verify_request_count(test_id, "POST", "/sandbox/payment/simulate", None, 1)


def test_sandbox_simulate_payment_throws_bad_request_error() -> None:
    """Test simulatePayment endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.simulate_payment.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_payment(
            payment_id="payment_id",
            webhook="webhook",
            status="status",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/payment/simulate", None, 1)


def test_sandbox_simulate_payment_throws_unauthorized_error() -> None:
    """Test simulatePayment endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.simulate_payment.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_payment(
            payment_id="payment_id",
            webhook="webhook",
            status="status",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/payment/simulate", None, 1)


def test_sandbox_simulate_payment_throws_too_many_requests_error() -> None:
    """Test simulatePayment endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.simulate_payment.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_payment(
            payment_id="payment_id",
            webhook="webhook",
            status="status",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/payment/simulate", None, 1)


def test_sandbox_simulate_payment_throws_internal_server_error() -> None:
    """Test simulatePayment endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.simulate_payment.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_payment(
            payment_id="payment_id",
            webhook="webhook",
            status="status",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/payment/simulate", None, 1)


def test_sandbox_simulate_payment_throws_client_request_error() -> None:
    """Test simulatePayment endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.simulate_payment.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_payment(
            payment_id="payment_id",
            webhook="webhook",
            status="status",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/payment/simulate", None, 1)


def test_sandbox_simulate_payment_throws_server_error() -> None:
    """Test simulatePayment endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.simulate_payment.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_payment(
            payment_id="payment_id",
            webhook="webhook",
            status="status",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/payment/simulate", None, 1)


def test_sandbox_fire_bank_transfer_webhook() -> None:
    """Test fireBankTransferWebhook endpoint with WireMock"""
    test_id = "sandbox.fire_bank_transfer_webhook.0"
    client = get_client(test_id)
    client.sandbox.fire_bank_transfer_webhook(
        webhook="webhook",
    )
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/fire_webhook", None, 1)


def test_sandbox_fire_bank_transfer_webhook_throws_bad_request_error() -> None:
    """Test fireBankTransferWebhook endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.fire_bank_transfer_webhook.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/fire_webhook", None, 1)


def test_sandbox_fire_bank_transfer_webhook_throws_unauthorized_error() -> None:
    """Test fireBankTransferWebhook endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.fire_bank_transfer_webhook.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/fire_webhook", None, 1)


def test_sandbox_fire_bank_transfer_webhook_throws_too_many_requests_error() -> None:
    """Test fireBankTransferWebhook endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.fire_bank_transfer_webhook.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/fire_webhook", None, 1)


def test_sandbox_fire_bank_transfer_webhook_throws_internal_server_error() -> None:
    """Test fireBankTransferWebhook endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.fire_bank_transfer_webhook.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/fire_webhook", None, 1)


def test_sandbox_fire_bank_transfer_webhook_throws_client_request_error() -> None:
    """Test fireBankTransferWebhook endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.fire_bank_transfer_webhook.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/fire_webhook", None, 1)


def test_sandbox_fire_bank_transfer_webhook_throws_server_error() -> None:
    """Test fireBankTransferWebhook endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.fire_bank_transfer_webhook.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_transfer_webhook(
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/bank_transfer/fire_webhook", None, 1)


def test_sandbox_fire_income_webhook() -> None:
    """Test fireIncomeWebhook endpoint with WireMock"""
    test_id = "sandbox.fire_income_webhook.0"
    client = get_client(test_id)
    client.sandbox.fire_income_webhook(
        item_id="item_id",
        webhook="webhook",
        webhook_code="INCOME_VERIFICATION",
    )
    verify_request_count(test_id, "POST", "/sandbox/income/fire_webhook", None, 1)


def test_sandbox_fire_income_webhook_throws_bad_request_error() -> None:
    """Test fireIncomeWebhook endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.fire_income_webhook.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_income_webhook(
            item_id="item_id",
            webhook="webhook",
            webhook_code="INCOME_VERIFICATION",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/income/fire_webhook", None, 1)


def test_sandbox_fire_income_webhook_throws_unauthorized_error() -> None:
    """Test fireIncomeWebhook endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.fire_income_webhook.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_income_webhook(
            item_id="item_id",
            webhook="webhook",
            webhook_code="INCOME_VERIFICATION",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/income/fire_webhook", None, 1)


def test_sandbox_fire_income_webhook_throws_too_many_requests_error() -> None:
    """Test fireIncomeWebhook endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.fire_income_webhook.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_income_webhook(
            item_id="item_id",
            webhook="webhook",
            webhook_code="INCOME_VERIFICATION",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/income/fire_webhook", None, 1)


def test_sandbox_fire_income_webhook_throws_internal_server_error() -> None:
    """Test fireIncomeWebhook endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.fire_income_webhook.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_income_webhook(
            item_id="item_id",
            webhook="webhook",
            webhook_code="INCOME_VERIFICATION",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/income/fire_webhook", None, 1)


def test_sandbox_fire_income_webhook_throws_client_request_error() -> None:
    """Test fireIncomeWebhook endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.fire_income_webhook.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_income_webhook(
            item_id="item_id",
            webhook="webhook",
            webhook_code="INCOME_VERIFICATION",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/income/fire_webhook", None, 1)


def test_sandbox_fire_income_webhook_throws_server_error() -> None:
    """Test fireIncomeWebhook endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.fire_income_webhook.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_income_webhook(
            item_id="item_id",
            webhook="webhook",
            webhook_code="INCOME_VERIFICATION",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/income/fire_webhook", None, 1)


def test_sandbox_fire_bank_income_webhook() -> None:
    """Test fireBankIncomeWebhook endpoint with WireMock"""
    test_id = "sandbox.fire_bank_income_webhook.0"
    client = get_client(test_id)
    client.sandbox.fire_bank_income_webhook(
        webhook_code="BANK_INCOME_REFRESH_UPDATE",
        webhook_fields={"user_id": "user_id"},
    )
    verify_request_count(test_id, "POST", "/sandbox/bank_income/fire_webhook", None, 1)


def test_sandbox_fire_bank_income_webhook_throws_bad_request_error() -> None:
    """Test fireBankIncomeWebhook endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.fire_bank_income_webhook.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_income_webhook(
            webhook_code="BANK_INCOME_REFRESH_UPDATE",
            webhook_fields={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/bank_income/fire_webhook", None, 1)


def test_sandbox_fire_bank_income_webhook_throws_unauthorized_error() -> None:
    """Test fireBankIncomeWebhook endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.fire_bank_income_webhook.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_income_webhook(
            webhook_code="BANK_INCOME_REFRESH_UPDATE",
            webhook_fields={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/bank_income/fire_webhook", None, 1)


def test_sandbox_fire_bank_income_webhook_throws_too_many_requests_error() -> None:
    """Test fireBankIncomeWebhook endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.fire_bank_income_webhook.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_income_webhook(
            webhook_code="BANK_INCOME_REFRESH_UPDATE",
            webhook_fields={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/bank_income/fire_webhook", None, 1)


def test_sandbox_fire_bank_income_webhook_throws_internal_server_error() -> None:
    """Test fireBankIncomeWebhook endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.fire_bank_income_webhook.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_income_webhook(
            webhook_code="BANK_INCOME_REFRESH_UPDATE",
            webhook_fields={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/bank_income/fire_webhook", None, 1)


def test_sandbox_fire_bank_income_webhook_throws_client_request_error() -> None:
    """Test fireBankIncomeWebhook endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.fire_bank_income_webhook.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_income_webhook(
            webhook_code="BANK_INCOME_REFRESH_UPDATE",
            webhook_fields={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/bank_income/fire_webhook", None, 1)


def test_sandbox_fire_bank_income_webhook_throws_server_error() -> None:
    """Test fireBankIncomeWebhook endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.fire_bank_income_webhook.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.fire_bank_income_webhook(
            webhook_code="BANK_INCOME_REFRESH_UPDATE",
            webhook_fields={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/bank_income/fire_webhook", None, 1)


def test_sandbox_update_cra_cashflow_updates() -> None:
    """Test updateCraCashflowUpdates endpoint with WireMock"""
    test_id = "sandbox.update_cra_cashflow_updates.0"
    client = get_client(test_id)
    client.sandbox.update_cra_cashflow_updates()
    verify_request_count(test_id, "POST", "/sandbox/cra/cashflow_updates/update", None, 1)


def test_sandbox_update_cra_cashflow_updates_throws_bad_request_error() -> None:
    """Test updateCraCashflowUpdates endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.update_cra_cashflow_updates.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.update_cra_cashflow_updates()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/cra/cashflow_updates/update", None, 1)


def test_sandbox_update_cra_cashflow_updates_throws_unauthorized_error() -> None:
    """Test updateCraCashflowUpdates endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.update_cra_cashflow_updates.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.update_cra_cashflow_updates()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/cra/cashflow_updates/update", None, 1)


def test_sandbox_update_cra_cashflow_updates_throws_too_many_requests_error() -> None:
    """Test updateCraCashflowUpdates endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.update_cra_cashflow_updates.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.update_cra_cashflow_updates()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/cra/cashflow_updates/update", None, 1)


def test_sandbox_update_cra_cashflow_updates_throws_internal_server_error() -> None:
    """Test updateCraCashflowUpdates endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.update_cra_cashflow_updates.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.update_cra_cashflow_updates()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/cra/cashflow_updates/update", None, 1)


def test_sandbox_update_cra_cashflow_updates_throws_client_request_error() -> None:
    """Test updateCraCashflowUpdates endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.update_cra_cashflow_updates.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.update_cra_cashflow_updates()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/cra/cashflow_updates/update", None, 1)


def test_sandbox_update_cra_cashflow_updates_throws_server_error() -> None:
    """Test updateCraCashflowUpdates endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.update_cra_cashflow_updates.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.update_cra_cashflow_updates()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/cra/cashflow_updates/update", None, 1)


def test_sandbox_simulate_cra_servicing() -> None:
    """Test simulateCraServicing endpoint with WireMock"""
    test_id = "sandbox.simulate_cra_servicing.0"
    client = get_client(test_id)
    client.sandbox.simulate_cra_servicing(
        subscription_id="subscription_id",
    )
    verify_request_count(test_id, "POST", "/sandbox/cra/servicing/simulate", None, 1)


def test_sandbox_simulate_cra_servicing_throws_bad_request_error() -> None:
    """Test simulateCraServicing endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.simulate_cra_servicing.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_cra_servicing(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/cra/servicing/simulate", None, 1)


def test_sandbox_simulate_cra_servicing_throws_unauthorized_error() -> None:
    """Test simulateCraServicing endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.simulate_cra_servicing.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_cra_servicing(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/cra/servicing/simulate", None, 1)


def test_sandbox_simulate_cra_servicing_throws_too_many_requests_error() -> None:
    """Test simulateCraServicing endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.simulate_cra_servicing.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_cra_servicing(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/cra/servicing/simulate", None, 1)


def test_sandbox_simulate_cra_servicing_throws_internal_server_error() -> None:
    """Test simulateCraServicing endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.simulate_cra_servicing.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_cra_servicing(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/cra/servicing/simulate", None, 1)


def test_sandbox_simulate_cra_servicing_throws_client_request_error() -> None:
    """Test simulateCraServicing endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.simulate_cra_servicing.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_cra_servicing(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/cra/servicing/simulate", None, 1)


def test_sandbox_simulate_cra_servicing_throws_server_error() -> None:
    """Test simulateCraServicing endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.simulate_cra_servicing.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.simulate_cra_servicing(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/cra/servicing/simulate", None, 1)


def test_sandbox_select_oauth_accounts() -> None:
    """Test selectOauthAccounts endpoint with WireMock"""
    test_id = "sandbox.select_oauth_accounts.0"
    client = get_client(test_id)
    client.sandbox.select_oauth_accounts(
        oauth_state_id="oauth_state_id",
        accounts=["accounts"],
    )
    verify_request_count(test_id, "POST", "/sandbox/oauth/select_accounts", None, 1)


def test_sandbox_select_oauth_accounts_throws_bad_request_error() -> None:
    """Test selectOauthAccounts endpoint error response (BadRequestError) with WireMock"""
    test_id = "sandbox.select_oauth_accounts.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.select_oauth_accounts(
            oauth_state_id="oauth_state_id",
            accounts=["accounts", "accounts"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/oauth/select_accounts", None, 1)


def test_sandbox_select_oauth_accounts_throws_unauthorized_error() -> None:
    """Test selectOauthAccounts endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "sandbox.select_oauth_accounts.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.select_oauth_accounts(
            oauth_state_id="oauth_state_id",
            accounts=["accounts", "accounts"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/sandbox/oauth/select_accounts", None, 1)


def test_sandbox_select_oauth_accounts_throws_too_many_requests_error() -> None:
    """Test selectOauthAccounts endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "sandbox.select_oauth_accounts.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.select_oauth_accounts(
            oauth_state_id="oauth_state_id",
            accounts=["accounts", "accounts"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/sandbox/oauth/select_accounts", None, 1)


def test_sandbox_select_oauth_accounts_throws_internal_server_error() -> None:
    """Test selectOauthAccounts endpoint error response (InternalServerError) with WireMock"""
    test_id = "sandbox.select_oauth_accounts.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.select_oauth_accounts(
            oauth_state_id="oauth_state_id",
            accounts=["accounts", "accounts"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/oauth/select_accounts", None, 1)


def test_sandbox_select_oauth_accounts_throws_client_request_error() -> None:
    """Test selectOauthAccounts endpoint error response (ClientRequestError) with WireMock"""
    test_id = "sandbox.select_oauth_accounts.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.select_oauth_accounts(
            oauth_state_id="oauth_state_id",
            accounts=["accounts", "accounts"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/sandbox/oauth/select_accounts", None, 1)


def test_sandbox_select_oauth_accounts_throws_server_error() -> None:
    """Test selectOauthAccounts endpoint error response (ServerError) with WireMock"""
    test_id = "sandbox.select_oauth_accounts.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.sandbox.select_oauth_accounts(
            oauth_state_id="oauth_state_id",
            accounts=["accounts", "accounts"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/sandbox/oauth/select_accounts", None, 1)
