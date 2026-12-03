import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_institutions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "institutions.get.0"
    client = get_client(test_id)
    client.institutions.get(
        count=1,
        offset=1,
        country_codes=["US"],
    )
    verify_request_count(test_id, "POST", "/institutions/get", None, 1)


def test_institutions_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "institutions.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get(
            count=500,
            offset=1,
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/institutions/get", None, 1)


def test_institutions_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "institutions.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get(
            count=500,
            offset=1,
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/institutions/get", None, 1)


def test_institutions_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "institutions.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get(
            count=500,
            offset=1,
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/institutions/get", None, 1)


def test_institutions_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "institutions.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get(
            count=500,
            offset=1,
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/institutions/get", None, 1)


def test_institutions_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "institutions.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get(
            count=500,
            offset=1,
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/institutions/get", None, 1)


def test_institutions_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "institutions.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get(
            count=500,
            offset=1,
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/institutions/get", None, 1)


def test_institutions_search() -> None:
    """Test search endpoint with WireMock"""
    test_id = "institutions.search.0"
    client = get_client(test_id)
    client.institutions.search(
        query="query",
        country_codes=["US"],
    )
    verify_request_count(test_id, "POST", "/institutions/search", None, 1)


def test_institutions_search_throws_bad_request_error() -> None:
    """Test search endpoint error response (BadRequestError) with WireMock"""
    test_id = "institutions.search.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.search(
            query="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/institutions/search", None, 1)


def test_institutions_search_throws_unauthorized_error() -> None:
    """Test search endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "institutions.search.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.search(
            query="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/institutions/search", None, 1)


def test_institutions_search_throws_too_many_requests_error() -> None:
    """Test search endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "institutions.search.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.search(
            query="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/institutions/search", None, 1)


def test_institutions_search_throws_internal_server_error() -> None:
    """Test search endpoint error response (InternalServerError) with WireMock"""
    test_id = "institutions.search.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.search(
            query="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/institutions/search", None, 1)


def test_institutions_search_throws_client_request_error() -> None:
    """Test search endpoint error response (ClientRequestError) with WireMock"""
    test_id = "institutions.search.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.search(
            query="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/institutions/search", None, 1)


def test_institutions_search_throws_server_error() -> None:
    """Test search endpoint error response (ServerError) with WireMock"""
    test_id = "institutions.search.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.search(
            query="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/institutions/search", None, 1)


def test_institutions_get_by_id() -> None:
    """Test getById endpoint with WireMock"""
    test_id = "institutions.get_by_id.0"
    client = get_client(test_id)
    client.institutions.get_by_id(
        institution_id="institution_id",
        country_codes=["US"],
    )
    verify_request_count(test_id, "POST", "/institutions/get_by_id", None, 1)


def test_institutions_get_by_id_throws_bad_request_error() -> None:
    """Test getById endpoint error response (BadRequestError) with WireMock"""
    test_id = "institutions.get_by_id.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get_by_id(
            institution_id="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/institutions/get_by_id", None, 1)


def test_institutions_get_by_id_throws_unauthorized_error() -> None:
    """Test getById endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "institutions.get_by_id.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get_by_id(
            institution_id="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/institutions/get_by_id", None, 1)


def test_institutions_get_by_id_throws_too_many_requests_error() -> None:
    """Test getById endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "institutions.get_by_id.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get_by_id(
            institution_id="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/institutions/get_by_id", None, 1)


def test_institutions_get_by_id_throws_internal_server_error() -> None:
    """Test getById endpoint error response (InternalServerError) with WireMock"""
    test_id = "institutions.get_by_id.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get_by_id(
            institution_id="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/institutions/get_by_id", None, 1)


def test_institutions_get_by_id_throws_client_request_error() -> None:
    """Test getById endpoint error response (ClientRequestError) with WireMock"""
    test_id = "institutions.get_by_id.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get_by_id(
            institution_id="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/institutions/get_by_id", None, 1)


def test_institutions_get_by_id_throws_server_error() -> None:
    """Test getById endpoint error response (ServerError) with WireMock"""
    test_id = "institutions.get_by_id.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.institutions.get_by_id(
            institution_id="x",
            country_codes=["US", "US"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/institutions/get_by_id", None, 1)
