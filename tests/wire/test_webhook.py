import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_webhook_get_verification_key() -> None:
    """Test getVerificationKey endpoint with WireMock"""
    test_id = "webhook.get_verification_key.0"
    client = get_client(test_id)
    client.webhook.get_verification_key(
        key_id="key_id",
    )
    verify_request_count(test_id, "POST", "/webhook_verification_key/get", None, 1)


def test_webhook_get_verification_key_throws_bad_request_error() -> None:
    """Test getVerificationKey endpoint error response (BadRequestError) with WireMock"""
    test_id = "webhook.get_verification_key.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook.get_verification_key(
            key_id="key_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/webhook_verification_key/get", None, 1)


def test_webhook_get_verification_key_throws_unauthorized_error() -> None:
    """Test getVerificationKey endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "webhook.get_verification_key.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook.get_verification_key(
            key_id="key_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/webhook_verification_key/get", None, 1)


def test_webhook_get_verification_key_throws_too_many_requests_error() -> None:
    """Test getVerificationKey endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "webhook.get_verification_key.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook.get_verification_key(
            key_id="key_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/webhook_verification_key/get", None, 1)


def test_webhook_get_verification_key_throws_internal_server_error() -> None:
    """Test getVerificationKey endpoint error response (InternalServerError) with WireMock"""
    test_id = "webhook.get_verification_key.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook.get_verification_key(
            key_id="key_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/webhook_verification_key/get", None, 1)


def test_webhook_get_verification_key_throws_client_request_error() -> None:
    """Test getVerificationKey endpoint error response (ClientRequestError) with WireMock"""
    test_id = "webhook.get_verification_key.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook.get_verification_key(
            key_id="key_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/webhook_verification_key/get", None, 1)


def test_webhook_get_verification_key_throws_server_error() -> None:
    """Test getVerificationKey endpoint error response (ServerError) with WireMock"""
    test_id = "webhook.get_verification_key.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.webhook.get_verification_key(
            key_id="key_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/webhook_verification_key/get", None, 1)
