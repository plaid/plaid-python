import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_employers_search() -> None:
    """Test search endpoint with WireMock"""
    test_id = "employers.search.0"
    client = get_client(test_id)
    client.employers.search(
        query="query",
        products=["products"],
    )
    verify_request_count(test_id, "POST", "/employers/search", None, 1)


def test_employers_search_throws_bad_request_error() -> None:
    """Test search endpoint error response (BadRequestError) with WireMock"""
    test_id = "employers.search.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employers.search(
            query="query",
            products=["products", "products"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/employers/search", None, 1)


def test_employers_search_throws_unauthorized_error() -> None:
    """Test search endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "employers.search.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employers.search(
            query="query",
            products=["products", "products"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/employers/search", None, 1)


def test_employers_search_throws_too_many_requests_error() -> None:
    """Test search endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "employers.search.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employers.search(
            query="query",
            products=["products", "products"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/employers/search", None, 1)


def test_employers_search_throws_internal_server_error() -> None:
    """Test search endpoint error response (InternalServerError) with WireMock"""
    test_id = "employers.search.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employers.search(
            query="query",
            products=["products", "products"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/employers/search", None, 1)


def test_employers_search_throws_client_request_error() -> None:
    """Test search endpoint error response (ClientRequestError) with WireMock"""
    test_id = "employers.search.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employers.search(
            query="query",
            products=["products", "products"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/employers/search", None, 1)


def test_employers_search_throws_server_error() -> None:
    """Test search endpoint error response (ServerError) with WireMock"""
    test_id = "employers.search.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.employers.search(
            query="query",
            products=["products", "products"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/employers/search", None, 1)
