import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_session_create_token() -> None:
    """Test createToken endpoint with WireMock"""
    test_id = "session.create_token.0"
    client = get_client(test_id)
    client.session.create_token(
        template_id="template_id",
    )
    verify_request_count(test_id, "POST", "/session/token/create", None, 1)


def test_session_create_token_throws_bad_request_error() -> None:
    """Test createToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "session.create_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.session.create_token(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/session/token/create", None, 1)


def test_session_create_token_throws_unauthorized_error() -> None:
    """Test createToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "session.create_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.session.create_token(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/session/token/create", None, 1)


def test_session_create_token_throws_too_many_requests_error() -> None:
    """Test createToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "session.create_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.session.create_token(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/session/token/create", None, 1)


def test_session_create_token_throws_internal_server_error() -> None:
    """Test createToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "session.create_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.session.create_token(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/session/token/create", None, 1)


def test_session_create_token_throws_client_request_error() -> None:
    """Test createToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "session.create_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.session.create_token(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/session/token/create", None, 1)


def test_session_create_token_throws_server_error() -> None:
    """Test createToken endpoint error response (ServerError) with WireMock"""
    test_id = "session.create_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.session.create_token(
            template_id="template_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/session/token/create", None, 1)
