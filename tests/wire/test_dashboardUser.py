import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_dashboardUser_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "dashboard_user.get.0"
    client = get_client(test_id)
    client.dashboard_user.get(
        dashboard_user_id="54350110fedcbaf01234ffee",
    )
    verify_request_count(test_id, "POST", "/dashboard_user/get", None, 1)


def test_dashboardUser_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "dashboard_user.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.get(
            dashboard_user_id="dashboard_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/dashboard_user/get", None, 1)


def test_dashboardUser_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "dashboard_user.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.get(
            dashboard_user_id="dashboard_user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/dashboard_user/get", None, 1)


def test_dashboardUser_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "dashboard_user.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.get(
            dashboard_user_id="dashboard_user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/dashboard_user/get", None, 1)


def test_dashboardUser_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "dashboard_user.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.get(
            dashboard_user_id="dashboard_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/dashboard_user/get", None, 1)


def test_dashboardUser_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "dashboard_user.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.get(
            dashboard_user_id="dashboard_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/dashboard_user/get", None, 1)


def test_dashboardUser_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "dashboard_user.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.get(
            dashboard_user_id="dashboard_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/dashboard_user/get", None, 1)


def test_dashboardUser_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "dashboard_user.list_.0"
    client = get_client(test_id)
    client.dashboard_user.list()
    verify_request_count(test_id, "POST", "/dashboard_user/list", None, 1)


def test_dashboardUser_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "dashboard_user.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/dashboard_user/list", None, 1)


def test_dashboardUser_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "dashboard_user.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.list()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/dashboard_user/list", None, 1)


def test_dashboardUser_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "dashboard_user.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.list()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/dashboard_user/list", None, 1)


def test_dashboardUser_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "dashboard_user.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/dashboard_user/list", None, 1)


def test_dashboardUser_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "dashboard_user.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.list()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/dashboard_user/list", None, 1)


def test_dashboardUser_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "dashboard_user.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.dashboard_user.list()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/dashboard_user/list", None, 1)
