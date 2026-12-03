import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_beaconReport_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "beacon_report.create.0"
    client = get_client(test_id)
    client.beacon_report.create(
        beacon_user_id="becusr_42cF1MNo42r9Xj",
        type="first_party",
        fraud_date=datetime.date.fromisoformat("1990-05-29"),
    )
    verify_request_count(test_id, "POST", "/beacon/report/create", None, 1)


def test_beaconReport_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_report.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.create(
            beacon_user_id="beacon_user_id",
            type="first_party",
            fraud_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report/create", None, 1)


def test_beaconReport_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_report.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.create(
            beacon_user_id="beacon_user_id",
            type="first_party",
            fraud_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/report/create", None, 1)


def test_beaconReport_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_report.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.create(
            beacon_user_id="beacon_user_id",
            type="first_party",
            fraud_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/report/create", None, 1)


def test_beaconReport_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_report.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.create(
            beacon_user_id="beacon_user_id",
            type="first_party",
            fraud_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report/create", None, 1)


def test_beaconReport_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_report.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.create(
            beacon_user_id="beacon_user_id",
            type="first_party",
            fraud_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report/create", None, 1)


def test_beaconReport_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_report.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.create(
            beacon_user_id="beacon_user_id",
            type="first_party",
            fraud_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report/create", None, 1)


def test_beaconReport_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "beacon_report.list_.0"
    client = get_client(test_id)
    client.beacon_report.list(
        beacon_user_id="becusr_42cF1MNo42r9Xj",
    )
    verify_request_count(test_id, "POST", "/beacon/report/list", None, 1)


def test_beaconReport_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_report.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report/list", None, 1)


def test_beaconReport_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_report.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/report/list", None, 1)


def test_beaconReport_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_report.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/report/list", None, 1)


def test_beaconReport_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_report.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report/list", None, 1)


def test_beaconReport_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_report.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report/list", None, 1)


def test_beaconReport_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_report.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.list(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report/list", None, 1)


def test_beaconReport_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "beacon_report.get.0"
    client = get_client(test_id)
    client.beacon_report.get(
        beacon_report_id="becrpt_11111111111111",
    )
    verify_request_count(test_id, "POST", "/beacon/report/get", None, 1)


def test_beaconReport_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_report.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.get(
            beacon_report_id="beacon_report_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report/get", None, 1)


def test_beaconReport_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_report.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.get(
            beacon_report_id="beacon_report_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/report/get", None, 1)


def test_beaconReport_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_report.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.get(
            beacon_report_id="beacon_report_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/report/get", None, 1)


def test_beaconReport_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_report.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.get(
            beacon_report_id="beacon_report_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report/get", None, 1)


def test_beaconReport_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_report.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.get(
            beacon_report_id="beacon_report_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/report/get", None, 1)


def test_beaconReport_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_report.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_report.get(
            beacon_report_id="beacon_report_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/report/get", None, 1)
