import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_beaconAccountRisk_evaluate() -> None:
    """Test evaluate endpoint with WireMock"""
    test_id = "beacon_account_risk.evaluate.0"
    client = get_client(test_id)
    client.beacon_account_risk.evaluate()
    verify_request_count(test_id, "POST", "/beacon/account_risk/v1/evaluate", None, 1)


def test_beaconAccountRisk_evaluate_throws_bad_request_error() -> None:
    """Test evaluate endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_account_risk.evaluate.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_account_risk.evaluate()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/account_risk/v1/evaluate", None, 1)


def test_beaconAccountRisk_evaluate_throws_unauthorized_error() -> None:
    """Test evaluate endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_account_risk.evaluate.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_account_risk.evaluate()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/account_risk/v1/evaluate", None, 1)


def test_beaconAccountRisk_evaluate_throws_too_many_requests_error() -> None:
    """Test evaluate endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_account_risk.evaluate.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_account_risk.evaluate()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/account_risk/v1/evaluate", None, 1)


def test_beaconAccountRisk_evaluate_throws_internal_server_error() -> None:
    """Test evaluate endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_account_risk.evaluate.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_account_risk.evaluate()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/account_risk/v1/evaluate", None, 1)


def test_beaconAccountRisk_evaluate_throws_client_request_error() -> None:
    """Test evaluate endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_account_risk.evaluate.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_account_risk.evaluate()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/account_risk/v1/evaluate", None, 1)


def test_beaconAccountRisk_evaluate_throws_server_error() -> None:
    """Test evaluate endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_account_risk.evaluate.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_account_risk.evaluate()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/account_risk/v1/evaluate", None, 1)
