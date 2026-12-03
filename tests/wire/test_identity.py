import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_identity_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "identity.get.0"
    client = get_client(test_id)
    client.identity.get(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/identity/get", None, 1)


def test_identity_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/get", None, 1)


def test_identity_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity/get", None, 1)


def test_identity_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity/get", None, 1)


def test_identity_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/get", None, 1)


def test_identity_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/get", None, 1)


def test_identity_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "identity.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/get", None, 1)


def test_identity_get_document_uploads() -> None:
    """Test getDocumentUploads endpoint with WireMock"""
    test_id = "identity.get_document_uploads.0"
    client = get_client(test_id)
    client.identity.get_document_uploads(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/identity/documents/uploads/get", None, 1)


def test_identity_get_document_uploads_throws_bad_request_error() -> None:
    """Test getDocumentUploads endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.get_document_uploads.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get_document_uploads(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/documents/uploads/get", None, 1)


def test_identity_get_document_uploads_throws_unauthorized_error() -> None:
    """Test getDocumentUploads endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.get_document_uploads.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get_document_uploads(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity/documents/uploads/get", None, 1)


def test_identity_get_document_uploads_throws_too_many_requests_error() -> None:
    """Test getDocumentUploads endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.get_document_uploads.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get_document_uploads(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity/documents/uploads/get", None, 1)


def test_identity_get_document_uploads_throws_internal_server_error() -> None:
    """Test getDocumentUploads endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.get_document_uploads.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get_document_uploads(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/documents/uploads/get", None, 1)


def test_identity_get_document_uploads_throws_client_request_error() -> None:
    """Test getDocumentUploads endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.get_document_uploads.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get_document_uploads(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/documents/uploads/get", None, 1)


def test_identity_get_document_uploads_throws_server_error() -> None:
    """Test getDocumentUploads endpoint error response (ServerError) with WireMock"""
    test_id = "identity.get_document_uploads.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.get_document_uploads(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/documents/uploads/get", None, 1)


def test_identity_match() -> None:
    """Test match endpoint with WireMock"""
    test_id = "identity.match.0"
    client = get_client(test_id)
    client.identity.match(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/identity/match", None, 1)


def test_identity_match_throws_bad_request_error() -> None:
    """Test match endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.match.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.match(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/match", None, 1)


def test_identity_match_throws_unauthorized_error() -> None:
    """Test match endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.match.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.match(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity/match", None, 1)


def test_identity_match_throws_too_many_requests_error() -> None:
    """Test match endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.match.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.match(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity/match", None, 1)


def test_identity_match_throws_internal_server_error() -> None:
    """Test match endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.match.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.match(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/match", None, 1)


def test_identity_match_throws_client_request_error() -> None:
    """Test match endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.match.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.match(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/match", None, 1)


def test_identity_match_throws_server_error() -> None:
    """Test match endpoint error response (ServerError) with WireMock"""
    test_id = "identity.match.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.match(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/match", None, 1)


def test_identity_list_matches() -> None:
    """Test listMatches endpoint with WireMock"""
    test_id = "identity.list_matches.0"
    client = get_client(test_id)
    client.identity.list_matches(
        start_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        end_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    )
    verify_request_count(test_id, "POST", "/identity/match/list", None, 1)


def test_identity_list_matches_throws_bad_request_error() -> None:
    """Test listMatches endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.list_matches.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.list_matches(
            start_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            end_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/match/list", None, 1)


def test_identity_list_matches_throws_unauthorized_error() -> None:
    """Test listMatches endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.list_matches.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.list_matches(
            start_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            end_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity/match/list", None, 1)


def test_identity_list_matches_throws_too_many_requests_error() -> None:
    """Test listMatches endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.list_matches.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.list_matches(
            start_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            end_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity/match/list", None, 1)


def test_identity_list_matches_throws_internal_server_error() -> None:
    """Test listMatches endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.list_matches.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.list_matches(
            start_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            end_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/match/list", None, 1)


def test_identity_list_matches_throws_client_request_error() -> None:
    """Test listMatches endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.list_matches.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.list_matches(
            start_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            end_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/match/list", None, 1)


def test_identity_list_matches_throws_server_error() -> None:
    """Test listMatches endpoint error response (ServerError) with WireMock"""
    test_id = "identity.list_matches.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.list_matches(
            start_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            end_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/match/list", None, 1)


def test_identity_refresh() -> None:
    """Test refresh endpoint with WireMock"""
    test_id = "identity.refresh.0"
    client = get_client(test_id)
    client.identity.refresh(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/identity/refresh", None, 1)


def test_identity_refresh_throws_bad_request_error() -> None:
    """Test refresh endpoint error response (BadRequestError) with WireMock"""
    test_id = "identity.refresh.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/refresh", None, 1)


def test_identity_refresh_throws_unauthorized_error() -> None:
    """Test refresh endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "identity.refresh.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/identity/refresh", None, 1)


def test_identity_refresh_throws_too_many_requests_error() -> None:
    """Test refresh endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "identity.refresh.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/identity/refresh", None, 1)


def test_identity_refresh_throws_internal_server_error() -> None:
    """Test refresh endpoint error response (InternalServerError) with WireMock"""
    test_id = "identity.refresh.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/refresh", None, 1)


def test_identity_refresh_throws_client_request_error() -> None:
    """Test refresh endpoint error response (ClientRequestError) with WireMock"""
    test_id = "identity.refresh.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/identity/refresh", None, 1)


def test_identity_refresh_throws_server_error() -> None:
    """Test refresh endpoint error response (ServerError) with WireMock"""
    test_id = "identity.refresh.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.identity.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/identity/refresh", None, 1)
