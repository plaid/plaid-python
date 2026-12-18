import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_businessVerification_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "business_verification.get.0"
    client = get_client(test_id)
    client.business_verification.get(
        business_verification_id="busver_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/business_verification/get", None, 1)


def test_businessVerification_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "business_verification.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.get(
            business_verification_id="business_verification_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/business_verification/get", None, 1)


def test_businessVerification_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "business_verification.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.get(
            business_verification_id="business_verification_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/business_verification/get", None, 1)


def test_businessVerification_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "business_verification.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.get(
            business_verification_id="business_verification_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/business_verification/get", None, 1)


def test_businessVerification_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "business_verification.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.get(
            business_verification_id="business_verification_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/business_verification/get", None, 1)


def test_businessVerification_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "business_verification.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.get(
            business_verification_id="business_verification_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/business_verification/get", None, 1)


def test_businessVerification_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "business_verification.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.get(
            business_verification_id="business_verification_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/business_verification/get", None, 1)


def test_businessVerification_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "business_verification.create.0"
    client = get_client(test_id)
    client.business_verification.create(
        template_id="busvtmp_4FrXJvfQU3zGUR",
        client_user_id="your-db-id-3b24110",
        business={"name": "Acme Corporation", "address": {"street": "123 Main St.", "city": "Pawnee", "country": "US"}},
    )
    verify_request_count(test_id, "POST", "/business_verification/create", None, 1)


def test_businessVerification_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "business_verification.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.create(
            template_id="x",
            client_user_id="client_user_id",
            business={"name": "name", "address": {"street": "street", "city": "city", "country": "country"}},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/business_verification/create", None, 1)


def test_businessVerification_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "business_verification.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.create(
            template_id="x",
            client_user_id="client_user_id",
            business={"name": "name", "address": {"street": "street", "city": "city", "country": "country"}},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/business_verification/create", None, 1)


def test_businessVerification_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "business_verification.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.create(
            template_id="x",
            client_user_id="client_user_id",
            business={"name": "name", "address": {"street": "street", "city": "city", "country": "country"}},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/business_verification/create", None, 1)


def test_businessVerification_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "business_verification.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.create(
            template_id="x",
            client_user_id="client_user_id",
            business={"name": "name", "address": {"street": "street", "city": "city", "country": "country"}},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/business_verification/create", None, 1)


def test_businessVerification_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "business_verification.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.create(
            template_id="x",
            client_user_id="client_user_id",
            business={"name": "name", "address": {"street": "street", "city": "city", "country": "country"}},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/business_verification/create", None, 1)


def test_businessVerification_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "business_verification.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.business_verification.create(
            template_id="x",
            client_user_id="client_user_id",
            business={"name": "name", "address": {"street": "street", "city": "city", "country": "country"}},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/business_verification/create", None, 1)
