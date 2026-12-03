import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_beaconReport_syndication_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "beacon_report.syndication.list_.0"
    client = get_client(test_id)
    client.beacon_report.syndication.list(
        beacon_user_id="becusr_42cF1MNo42r9Xj",
    )
    verify_request_count(test_id, "POST", "/beacon/report_syndication/list", None, 1)


def test_beaconReport_syndication_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_report.syndication.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report_syndication/list", None, 1)


def test_beaconReport_syndication_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_report.syndication.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/report_syndication/list", None, 1)


def test_beaconReport_syndication_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_report.syndication.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/report_syndication/list", None, 1)


def test_beaconReport_syndication_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_report.syndication.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report_syndication/list", None, 1)


def test_beaconReport_syndication_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_report.syndication.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report_syndication/list", None, 1)


def test_beaconReport_syndication_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_report.syndication.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report_syndication/list", None, 1)


def test_beaconReport_syndication_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "beacon_report.syndication.get.0"
    client = get_client(test_id)
    client.beacon_report.syndication.get(
        beacon_report_syndication_id="becrsn_11111111111111",
    )
    verify_request_count(test_id, "POST", "/beacon/report_syndication/get", None, 1)


def test_beaconReport_syndication_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_report.syndication.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.get(
            beacon_report_syndication_id="beacon_report_syndication_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report_syndication/get", None, 1)


def test_beaconReport_syndication_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_report.syndication.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.get(
            beacon_report_syndication_id="beacon_report_syndication_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/report_syndication/get", None, 1)


def test_beaconReport_syndication_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_report.syndication.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.get(
            beacon_report_syndication_id="beacon_report_syndication_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/report_syndication/get", None, 1)


def test_beaconReport_syndication_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_report.syndication.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.get(
            beacon_report_syndication_id="beacon_report_syndication_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report_syndication/get", None, 1)


def test_beaconReport_syndication_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_report.syndication.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.get(
            beacon_report_syndication_id="beacon_report_syndication_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report_syndication/get", None, 1)


def test_beaconReport_syndication_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_report.syndication.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.syndication.get(
            beacon_report_syndication_id="beacon_report_syndication_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report_syndication/get", None, 1)
