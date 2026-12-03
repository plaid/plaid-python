import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_oAuth_token() -> None:
    """Test token endpoint with WireMock"""
    test_id = "o_auth.token.0"
    client = get_client(test_id)
    client.o_auth.token(
        grant_type="refresh_token",
    )
    verify_request_count(test_id, "POST", "/oauth/token", None, 1)


def test_oAuth_token_throws_bad_request_error() -> None:
    """Test token endpoint error response (BadRequestError) with WireMock"""
    test_id = "o_auth.token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.token(
            grant_type="refresh_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/oauth/token", None, 1)


def test_oAuth_token_throws_unauthorized_error() -> None:
    """Test token endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "o_auth.token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.token(
            grant_type="refresh_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/oauth/token", None, 1)


def test_oAuth_token_throws_too_many_requests_error() -> None:
    """Test token endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "o_auth.token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.token(
            grant_type="refresh_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/oauth/token", None, 1)


def test_oAuth_token_throws_internal_server_error() -> None:
    """Test token endpoint error response (InternalServerError) with WireMock"""
    test_id = "o_auth.token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.token(
            grant_type="refresh_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/oauth/token", None, 1)


def test_oAuth_token_throws_client_request_error() -> None:
    """Test token endpoint error response (ClientRequestError) with WireMock"""
    test_id = "o_auth.token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.token(
            grant_type="refresh_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/oauth/token", None, 1)


def test_oAuth_token_throws_server_error() -> None:
    """Test token endpoint error response (ServerError) with WireMock"""
    test_id = "o_auth.token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.token(
            grant_type="refresh_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/oauth/token", None, 1)


def test_oAuth_introspect() -> None:
    """Test introspect endpoint with WireMock"""
    test_id = "o_auth.introspect.0"
    client = get_client(test_id)
    client.o_auth.introspect(
        token="token",
    )
    verify_request_count(test_id, "POST", "/oauth/introspect", None, 1)


def test_oAuth_introspect_throws_bad_request_error() -> None:
    """Test introspect endpoint error response (BadRequestError) with WireMock"""
    test_id = "o_auth.introspect.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.introspect(
            token="token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/oauth/introspect", None, 1)


def test_oAuth_introspect_throws_unauthorized_error() -> None:
    """Test introspect endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "o_auth.introspect.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.introspect(
            token="token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/oauth/introspect", None, 1)


def test_oAuth_introspect_throws_too_many_requests_error() -> None:
    """Test introspect endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "o_auth.introspect.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.introspect(
            token="token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/oauth/introspect", None, 1)


def test_oAuth_introspect_throws_internal_server_error() -> None:
    """Test introspect endpoint error response (InternalServerError) with WireMock"""
    test_id = "o_auth.introspect.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.introspect(
            token="token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/oauth/introspect", None, 1)


def test_oAuth_introspect_throws_client_request_error() -> None:
    """Test introspect endpoint error response (ClientRequestError) with WireMock"""
    test_id = "o_auth.introspect.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.introspect(
            token="token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/oauth/introspect", None, 1)


def test_oAuth_introspect_throws_server_error() -> None:
    """Test introspect endpoint error response (ServerError) with WireMock"""
    test_id = "o_auth.introspect.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.introspect(
            token="token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/oauth/introspect", None, 1)


def test_oAuth_revoke() -> None:
    """Test revoke endpoint with WireMock"""
    test_id = "o_auth.revoke.0"
    client = get_client(test_id)
    client.o_auth.revoke(
        token="token",
    )
    verify_request_count(test_id, "POST", "/oauth/revoke", None, 1)


def test_oAuth_revoke_throws_bad_request_error() -> None:
    """Test revoke endpoint error response (BadRequestError) with WireMock"""
    test_id = "o_auth.revoke.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.revoke(
            token="token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/oauth/revoke", None, 1)


def test_oAuth_revoke_throws_unauthorized_error() -> None:
    """Test revoke endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "o_auth.revoke.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.revoke(
            token="token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/oauth/revoke", None, 1)


def test_oAuth_revoke_throws_too_many_requests_error() -> None:
    """Test revoke endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "o_auth.revoke.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.revoke(
            token="token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/oauth/revoke", None, 1)


def test_oAuth_revoke_throws_internal_server_error() -> None:
    """Test revoke endpoint error response (InternalServerError) with WireMock"""
    test_id = "o_auth.revoke.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.revoke(
            token="token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/oauth/revoke", None, 1)


def test_oAuth_revoke_throws_client_request_error() -> None:
    """Test revoke endpoint error response (ClientRequestError) with WireMock"""
    test_id = "o_auth.revoke.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.revoke(
            token="token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/oauth/revoke", None, 1)


def test_oAuth_revoke_throws_server_error() -> None:
    """Test revoke endpoint error response (ServerError) with WireMock"""
    test_id = "o_auth.revoke.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.o_auth.revoke(
            token="token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/oauth/revoke", None, 1)
