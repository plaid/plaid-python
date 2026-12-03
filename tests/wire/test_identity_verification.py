import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_identity_verification_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "identity.verification.create.0"
    client = get_client(test_id)
    client.identity.verification.create(
        is_shareable=True,
        template_id="idvtmp_4FrXJvfQU3zGUR",
        gave_consent=True,
    )
    verify_request_count(test_id, "POST", "/identity_verification/create", None, 1)


def test_identity_verification_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.verification.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create(
            is_shareable=True,
            template_id="template_id",
            gave_consent=True,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/create", None, 1)


def test_identity_verification_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.verification.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create(
            is_shareable=True,
            template_id="template_id",
            gave_consent=True,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity_verification/create", None, 1)


def test_identity_verification_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.verification.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create(
            is_shareable=True,
            template_id="template_id",
            gave_consent=True,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity_verification/create", None, 1)


def test_identity_verification_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.verification.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create(
            is_shareable=True,
            template_id="template_id",
            gave_consent=True,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/create", None, 1)


def test_identity_verification_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.verification.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create(
            is_shareable=True,
            template_id="template_id",
            gave_consent=True,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/create", None, 1)


def test_identity_verification_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "identity.verification.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create(
            is_shareable=True,
            template_id="template_id",
            gave_consent=True,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/create", None, 1)


def test_identity_verification_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "identity.verification.get.0"
    client = get_client(test_id)
    client.identity.verification.get(
        identity_verification_id="idv_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/identity_verification/get", None, 1)


def test_identity_verification_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.verification.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.get(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/get", None, 1)


def test_identity_verification_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.verification.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.get(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity_verification/get", None, 1)


def test_identity_verification_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.verification.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.get(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity_verification/get", None, 1)


def test_identity_verification_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.verification.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.get(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/get", None, 1)


def test_identity_verification_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.verification.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.get(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/get", None, 1)


def test_identity_verification_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "identity.verification.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.get(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/get", None, 1)


def test_identity_verification_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "identity.verification.list_.0"
    client = get_client(test_id)
    client.identity.verification.list(
        template_id="idvtmp_4FrXJvfQU3zGUR",
    )
    verify_request_count(test_id, "POST", "/identity_verification/list", None, 1)


def test_identity_verification_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.verification.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.list(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/list", None, 1)


def test_identity_verification_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.verification.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.list(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity_verification/list", None, 1)


def test_identity_verification_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.verification.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.list(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity_verification/list", None, 1)


def test_identity_verification_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.verification.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.list(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/list", None, 1)


def test_identity_verification_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.verification.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.list(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/list", None, 1)


def test_identity_verification_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "identity.verification.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.list(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/list", None, 1)


def test_identity_verification_retry() -> None:
    """Test retry endpoint with WireMock"""
    test_id = "identity.verification.retry.0"
    client = get_client(test_id)
    client.identity.verification.retry(
        client_user_id="your-db-id-3b24110",
        template_id="idvtmp_4FrXJvfQU3zGUR",
        strategy="reset",
    )
    verify_request_count(test_id, "POST", "/identity_verification/retry", None, 1)


def test_identity_verification_retry_throws_bad_request_error() -> None:
    """Test retry endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.verification.retry.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.retry(
            client_user_id="client_user_id",
            template_id="template_id",
            strategy="reset",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/retry", None, 1)


def test_identity_verification_retry_throws_unauthorized_error() -> None:
    """Test retry endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.verification.retry.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.retry(
            client_user_id="client_user_id",
            template_id="template_id",
            strategy="reset",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity_verification/retry", None, 1)


def test_identity_verification_retry_throws_too_many_requests_error() -> None:
    """Test retry endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.verification.retry.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.retry(
            client_user_id="client_user_id",
            template_id="template_id",
            strategy="reset",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity_verification/retry", None, 1)


def test_identity_verification_retry_throws_internal_server_error() -> None:
    """Test retry endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.verification.retry.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.retry(
            client_user_id="client_user_id",
            template_id="template_id",
            strategy="reset",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/retry", None, 1)


def test_identity_verification_retry_throws_client_request_error() -> None:
    """Test retry endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.verification.retry.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.retry(
            client_user_id="client_user_id",
            template_id="template_id",
            strategy="reset",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/retry", None, 1)


def test_identity_verification_retry_throws_server_error() -> None:
    """Test retry endpoint error response (ServerError) with WireMock"""
    test_id = "identity.verification.retry.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.retry(
            client_user_id="client_user_id",
            template_id="template_id",
            strategy="reset",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/retry", None, 1)


def test_identity_verification_create_autofill() -> None:
    """Test createAutofill endpoint with WireMock"""
    test_id = "identity.verification.create_autofill.0"
    client = get_client(test_id)
    client.identity.verification.create_autofill(
        identity_verification_id="flwses_42cF1MNo42r9Xj",
    )
    verify_request_count(test_id, "POST", "/identity_verification/autofill/create", None, 1)


def test_identity_verification_create_autofill_throws_bad_request_error() -> None:
    """Test createAutofill endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.verification.create_autofill.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create_autofill(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/autofill/create", None, 1)


def test_identity_verification_create_autofill_throws_unauthorized_error() -> None:
    """Test createAutofill endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.verification.create_autofill.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create_autofill(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity_verification/autofill/create", None, 1)


def test_identity_verification_create_autofill_throws_too_many_requests_error() -> None:
    """Test createAutofill endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.verification.create_autofill.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create_autofill(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity_verification/autofill/create", None, 1)


def test_identity_verification_create_autofill_throws_internal_server_error() -> None:
    """Test createAutofill endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.verification.create_autofill.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create_autofill(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/autofill/create", None, 1)


def test_identity_verification_create_autofill_throws_client_request_error() -> None:
    """Test createAutofill endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.verification.create_autofill.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create_autofill(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity_verification/autofill/create", None, 1)


def test_identity_verification_create_autofill_throws_server_error() -> None:
    """Test createAutofill endpoint error response (ServerError) with WireMock"""
    test_id = "identity.verification.create_autofill.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.verification.create_autofill(
            identity_verification_id="identity_verification_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity_verification/autofill/create", None, 1)
