import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_link_create_token() -> None:
    """Test createToken endpoint with WireMock"""
    test_id = "link.create_token.0"
    client = get_client(test_id)
    client.link.create_token(
        client_name="client_name",
        language="language",
        country_codes=["US"],
    )
    verify_request_count(test_id, "POST", "/link/token/create", None, 1)


def test_link_create_token_throws_bad_request_error() -> None:
    """Test createToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "link.create_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.create_token(
            client_name="x",
            language="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/link/token/create", None, 1)


def test_link_create_token_throws_unauthorized_error() -> None:
    """Test createToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "link.create_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.create_token(
            client_name="x",
            language="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/link/token/create", None, 1)


def test_link_create_token_throws_too_many_requests_error() -> None:
    """Test createToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "link.create_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.create_token(
            client_name="x",
            language="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/link/token/create", None, 1)


def test_link_create_token_throws_internal_server_error() -> None:
    """Test createToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "link.create_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.create_token(
            client_name="x",
            language="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/link/token/create", None, 1)


def test_link_create_token_throws_client_request_error() -> None:
    """Test createToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "link.create_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.create_token(
            client_name="x",
            language="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/link/token/create", None, 1)


def test_link_create_token_throws_server_error() -> None:
    """Test createToken endpoint error response (ServerError) with WireMock"""
    test_id = "link.create_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.create_token(
            client_name="x",
            language="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/link/token/create", None, 1)


def test_link_get_token() -> None:
    """Test getToken endpoint with WireMock"""
    test_id = "link.get_token.0"
    client = get_client(test_id)
    client.link.get_token(
        link_token="link_token",
    )
    verify_request_count(test_id, "POST", "/link/token/get", None, 1)


def test_link_get_token_throws_bad_request_error() -> None:
    """Test getToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "link.get_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.get_token(
            link_token="link_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/link/token/get", None, 1)


def test_link_get_token_throws_unauthorized_error() -> None:
    """Test getToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "link.get_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.get_token(
            link_token="link_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/link/token/get", None, 1)


def test_link_get_token_throws_too_many_requests_error() -> None:
    """Test getToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "link.get_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.get_token(
            link_token="link_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/link/token/get", None, 1)


def test_link_get_token_throws_internal_server_error() -> None:
    """Test getToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "link.get_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.get_token(
            link_token="link_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/link/token/get", None, 1)


def test_link_get_token_throws_client_request_error() -> None:
    """Test getToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "link.get_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.get_token(
            link_token="link_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/link/token/get", None, 1)


def test_link_get_token_throws_server_error() -> None:
    """Test getToken endpoint error response (ServerError) with WireMock"""
    test_id = "link.get_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.get_token(
            link_token="link_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/link/token/get", None, 1)


def test_link_exchange_oauth_correlation_id() -> None:
    """Test exchangeOauthCorrelationId endpoint with WireMock"""
    test_id = "link.exchange_oauth_correlation_id.0"
    client = get_client(test_id)
    client.link.exchange_oauth_correlation_id(
        link_correlation_id="link_correlation_id",
    )
    verify_request_count(test_id, "POST", "/link/oauth/correlation_id/exchange", None, 1)


def test_link_exchange_oauth_correlation_id_throws_bad_request_error() -> None:
    """Test exchangeOauthCorrelationId endpoint error response (BadRequestError) with WireMock"""
    test_id = "link.exchange_oauth_correlation_id.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.exchange_oauth_correlation_id(
            link_correlation_id="link_correlation_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/link/oauth/correlation_id/exchange", None, 1)


def test_link_exchange_oauth_correlation_id_throws_unauthorized_error() -> None:
    """Test exchangeOauthCorrelationId endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "link.exchange_oauth_correlation_id.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.exchange_oauth_correlation_id(
            link_correlation_id="link_correlation_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/link/oauth/correlation_id/exchange", None, 1)


def test_link_exchange_oauth_correlation_id_throws_too_many_requests_error() -> None:
    """Test exchangeOauthCorrelationId endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "link.exchange_oauth_correlation_id.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.exchange_oauth_correlation_id(
            link_correlation_id="link_correlation_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/link/oauth/correlation_id/exchange", None, 1)


def test_link_exchange_oauth_correlation_id_throws_internal_server_error() -> None:
    """Test exchangeOauthCorrelationId endpoint error response (InternalServerError) with WireMock"""
    test_id = "link.exchange_oauth_correlation_id.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.exchange_oauth_correlation_id(
            link_correlation_id="link_correlation_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/link/oauth/correlation_id/exchange", None, 1)


def test_link_exchange_oauth_correlation_id_throws_client_request_error() -> None:
    """Test exchangeOauthCorrelationId endpoint error response (ClientRequestError) with WireMock"""
    test_id = "link.exchange_oauth_correlation_id.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.exchange_oauth_correlation_id(
            link_correlation_id="link_correlation_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/link/oauth/correlation_id/exchange", None, 1)


def test_link_exchange_oauth_correlation_id_throws_server_error() -> None:
    """Test exchangeOauthCorrelationId endpoint error response (ServerError) with WireMock"""
    test_id = "link.exchange_oauth_correlation_id.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.link.exchange_oauth_correlation_id(
            link_correlation_id="link_correlation_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/link/oauth/correlation_id/exchange", None, 1)
