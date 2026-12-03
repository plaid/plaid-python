import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_paymentProfile_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "payment_profile.create.0"
    client = get_client(test_id)
    client.payment_profile.create()
    verify_request_count(test_id, "POST", "/payment_profile/create", None, 1)


def test_paymentProfile_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_profile.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.create()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_profile/create", None, 1)


def test_paymentProfile_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_profile.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.create()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_profile/create", None, 1)


def test_paymentProfile_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_profile.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.create()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_profile/create", None, 1)


def test_paymentProfile_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_profile.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.create()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_profile/create", None, 1)


def test_paymentProfile_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_profile.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.create()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_profile/create", None, 1)


def test_paymentProfile_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "payment_profile.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.create()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_profile/create", None, 1)


def test_paymentProfile_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "payment_profile.get.0"
    client = get_client(test_id)
    client.payment_profile.get(
        payment_profile_token="payment_profile_token",
    )
    verify_request_count(test_id, "POST", "/payment_profile/get", None, 1)


def test_paymentProfile_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_profile.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.get(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_profile/get", None, 1)


def test_paymentProfile_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_profile.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.get(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_profile/get", None, 1)


def test_paymentProfile_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_profile.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.get(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_profile/get", None, 1)


def test_paymentProfile_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_profile.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.get(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_profile/get", None, 1)


def test_paymentProfile_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_profile.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.get(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_profile/get", None, 1)


def test_paymentProfile_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "payment_profile.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.get(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_profile/get", None, 1)


def test_paymentProfile_remove() -> None:
    """Test remove endpoint with WireMock"""
    test_id = "payment_profile.remove.0"
    client = get_client(test_id)
    client.payment_profile.remove(
        payment_profile_token="payment_profile_token",
    )
    verify_request_count(test_id, "POST", "/payment_profile/remove", None, 1)


def test_paymentProfile_remove_throws_bad_request_error() -> None:
    """Test remove endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_profile.remove.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.remove(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_profile/remove", None, 1)


def test_paymentProfile_remove_throws_unauthorized_error() -> None:
    """Test remove endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_profile.remove.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.remove(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_profile/remove", None, 1)


def test_paymentProfile_remove_throws_too_many_requests_error() -> None:
    """Test remove endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_profile.remove.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.remove(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_profile/remove", None, 1)


def test_paymentProfile_remove_throws_internal_server_error() -> None:
    """Test remove endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_profile.remove.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.remove(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_profile/remove", None, 1)


def test_paymentProfile_remove_throws_client_request_error() -> None:
    """Test remove endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_profile.remove.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.remove(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_profile/remove", None, 1)


def test_paymentProfile_remove_throws_server_error() -> None:
    """Test remove endpoint error response (ServerError) with WireMock"""
    test_id = "payment_profile.remove.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_profile.remove(
            payment_profile_token="payment_profile_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_profile/remove", None, 1)
