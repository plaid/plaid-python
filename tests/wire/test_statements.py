import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_statements_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "statements.list_.0"
    client = get_client(test_id)
    client.statements.list(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/statements/list", None, 1)


def test_statements_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "statements.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.list(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/statements/list", None, 1)


def test_statements_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "statements.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.list(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/statements/list", None, 1)


def test_statements_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "statements.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.list(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/statements/list", None, 1)


def test_statements_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "statements.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.list(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/statements/list", None, 1)


def test_statements_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "statements.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.list(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/statements/list", None, 1)


def test_statements_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "statements.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.list(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/statements/list", None, 1)


def test_statements_download() -> None:
    """Test download endpoint error response (BadRequestError) with WireMock"""
    test_id = "statements.download.0"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.statements.download(
            access_token="access_token",
            statement_id="statement_id",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/statements/download", None, 1)


def test_statements_download_throws_unauthorized_error() -> None:
    """Test download endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "statements.download.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.statements.download(
            access_token="access_token",
            statement_id="statement_id",
        ):
            pass
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/statements/download", None, 1)


def test_statements_download_throws_too_many_requests_error() -> None:
    """Test download endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "statements.download.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.statements.download(
            access_token="access_token",
            statement_id="statement_id",
        ):
            pass
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/statements/download", None, 1)


def test_statements_download_throws_internal_server_error() -> None:
    """Test download endpoint error response (InternalServerError) with WireMock"""
    test_id = "statements.download.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.statements.download(
            access_token="access_token",
            statement_id="statement_id",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/statements/download", None, 1)


def test_statements_download_throws_client_request_error() -> None:
    """Test download endpoint error response (ClientRequestError) with WireMock"""
    test_id = "statements.download.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.statements.download(
            access_token="access_token",
            statement_id="statement_id",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/statements/download", None, 1)


def test_statements_download_throws_server_error() -> None:
    """Test download endpoint error response (ServerError) with WireMock"""
    test_id = "statements.download.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.statements.download(
            access_token="access_token",
            statement_id="statement_id",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/statements/download", None, 1)


def test_statements_refresh() -> None:
    """Test refresh endpoint with WireMock"""
    test_id = "statements.refresh.0"
    client = get_client(test_id)
    client.statements.refresh(
        access_token="access_token",
        start_date=datetime.date.fromisoformat("2023-01-15"),
        end_date=datetime.date.fromisoformat("2023-01-15"),
    )
    verify_request_count(test_id, "POST", "/statements/refresh", None, 1)


def test_statements_refresh_throws_bad_request_error() -> None:
    """Test refresh endpoint error response (BadRequestError) with WireMock"""
    test_id = "statements.refresh.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.refresh(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/statements/refresh", None, 1)


def test_statements_refresh_throws_unauthorized_error() -> None:
    """Test refresh endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "statements.refresh.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.refresh(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/statements/refresh", None, 1)


def test_statements_refresh_throws_too_many_requests_error() -> None:
    """Test refresh endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "statements.refresh.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.refresh(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/statements/refresh", None, 1)


def test_statements_refresh_throws_internal_server_error() -> None:
    """Test refresh endpoint error response (InternalServerError) with WireMock"""
    test_id = "statements.refresh.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.refresh(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/statements/refresh", None, 1)


def test_statements_refresh_throws_client_request_error() -> None:
    """Test refresh endpoint error response (ClientRequestError) with WireMock"""
    test_id = "statements.refresh.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.refresh(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/statements/refresh", None, 1)


def test_statements_refresh_throws_server_error() -> None:
    """Test refresh endpoint error response (ServerError) with WireMock"""
    test_id = "statements.refresh.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.statements.refresh(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/statements/refresh", None, 1)
