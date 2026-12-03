import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_beaconUser_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "beacon_user.create.0"
    client = get_client(test_id)
    client.beacon_user.create(
        program_id="becprg_11111111111111",
        client_user_id="your-db-id-3b24110",
        user={"name": {"given_name": "Leslie", "family_name": "Knope"}},
    )
    verify_request_count(test_id, "POST", "/beacon/user/create", None, 1)


def test_beaconUser_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_user.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.create(
            program_id="program_id",
            client_user_id="client_user_id",
            user={"name": {"given_name": "given_name", "family_name": "family_name"}},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/create", None, 1)


def test_beaconUser_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_user.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.create(
            program_id="program_id",
            client_user_id="client_user_id",
            user={"name": {"given_name": "given_name", "family_name": "family_name"}},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/user/create", None, 1)


def test_beaconUser_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_user.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.create(
            program_id="program_id",
            client_user_id="client_user_id",
            user={"name": {"given_name": "given_name", "family_name": "family_name"}},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/user/create", None, 1)


def test_beaconUser_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_user.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.create(
            program_id="program_id",
            client_user_id="client_user_id",
            user={"name": {"given_name": "given_name", "family_name": "family_name"}},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/create", None, 1)


def test_beaconUser_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_user.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.create(
            program_id="program_id",
            client_user_id="client_user_id",
            user={"name": {"given_name": "given_name", "family_name": "family_name"}},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/create", None, 1)


def test_beaconUser_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_user.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.create(
            program_id="program_id",
            client_user_id="client_user_id",
            user={"name": {"given_name": "given_name", "family_name": "family_name"}},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/create", None, 1)


def test_beaconUser_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "beacon_user.get.0"
    client = get_client(test_id)
    client.beacon_user.get(
        beacon_user_id="becusr_42cF1MNo42r9Xj",
    )
    verify_request_count(test_id, "POST", "/beacon/user/get", None, 1)


def test_beaconUser_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_user.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/get", None, 1)


def test_beaconUser_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_user.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/user/get", None, 1)


def test_beaconUser_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_user.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/user/get", None, 1)


def test_beaconUser_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_user.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/get", None, 1)


def test_beaconUser_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_user.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/get", None, 1)


def test_beaconUser_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_user.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/get", None, 1)


def test_beaconUser_review() -> None:
    """Test review endpoint with WireMock"""
    test_id = "beacon_user.review.0"
    client = get_client(test_id)
    client.beacon_user.review(
        beacon_user_id="becusr_42cF1MNo42r9Xj",
        status="rejected",
    )
    verify_request_count(test_id, "POST", "/beacon/user/review", None, 1)


def test_beaconUser_review_throws_bad_request_error() -> None:
    """Test review endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_user.review.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.review(
            beacon_user_id="beacon_user_id",
            status="rejected",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/review", None, 1)


def test_beaconUser_review_throws_unauthorized_error() -> None:
    """Test review endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_user.review.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.review(
            beacon_user_id="beacon_user_id",
            status="rejected",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/user/review", None, 1)


def test_beaconUser_review_throws_too_many_requests_error() -> None:
    """Test review endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_user.review.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.review(
            beacon_user_id="beacon_user_id",
            status="rejected",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/user/review", None, 1)


def test_beaconUser_review_throws_internal_server_error() -> None:
    """Test review endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_user.review.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.review(
            beacon_user_id="beacon_user_id",
            status="rejected",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/review", None, 1)


def test_beaconUser_review_throws_client_request_error() -> None:
    """Test review endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_user.review.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.review(
            beacon_user_id="beacon_user_id",
            status="rejected",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/review", None, 1)


def test_beaconUser_review_throws_server_error() -> None:
    """Test review endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_user.review.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.review(
            beacon_user_id="beacon_user_id",
            status="rejected",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/review", None, 1)


def test_beaconUser_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "beacon_user.update.0"
    client = get_client(test_id)
    client.beacon_user.update(
        beacon_user_id="becusr_42cF1MNo42r9Xj",
    )
    verify_request_count(test_id, "POST", "/beacon/user/update", None, 1)


def test_beaconUser_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_user.update.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.update(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/update", None, 1)


def test_beaconUser_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_user.update.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.update(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/user/update", None, 1)


def test_beaconUser_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_user.update.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.update(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/user/update", None, 1)


def test_beaconUser_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_user.update.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.update(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/update", None, 1)


def test_beaconUser_update_throws_client_request_error() -> None:
    """Test update endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_user.update.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.update(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/update", None, 1)


def test_beaconUser_update_throws_server_error() -> None:
    """Test update endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_user.update.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.update(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/update", None, 1)


def test_beaconUser_list_history() -> None:
    """Test listHistory endpoint with WireMock"""
    test_id = "beacon_user.list_history.0"
    client = get_client(test_id)
    client.beacon_user.list_history(
        beacon_user_id="becusr_42cF1MNo42r9Xj",
    )
    verify_request_count(test_id, "POST", "/beacon/user/history/list", None, 1)


def test_beaconUser_list_history_throws_bad_request_error() -> None:
    """Test listHistory endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_user.list_history.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.list_history(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/history/list", None, 1)


def test_beaconUser_list_history_throws_unauthorized_error() -> None:
    """Test listHistory endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_user.list_history.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.list_history(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/user/history/list", None, 1)


def test_beaconUser_list_history_throws_too_many_requests_error() -> None:
    """Test listHistory endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_user.list_history.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.list_history(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/user/history/list", None, 1)


def test_beaconUser_list_history_throws_internal_server_error() -> None:
    """Test listHistory endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_user.list_history.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.list_history(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/history/list", None, 1)


def test_beaconUser_list_history_throws_client_request_error() -> None:
    """Test listHistory endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_user.list_history.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.list_history(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/history/list", None, 1)


def test_beaconUser_list_history_throws_server_error() -> None:
    """Test listHistory endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_user.list_history.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.list_history(
            beacon_user_id="beacon_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/history/list", None, 1)


def test_beaconUser_get_account_insights() -> None:
    """Test getAccountInsights endpoint with WireMock"""
    test_id = "beacon_user.get_account_insights.0"
    client = get_client(test_id)
    client.beacon_user.get_account_insights(
        beacon_user_id="becusr_42cF1MNo42r9Xj",
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/beacon/user/account_insights/get", None, 1)


def test_beaconUser_get_account_insights_throws_bad_request_error() -> None:
    """Test getAccountInsights endpoint error response (BadRequestError) with WireMock"""
    test_id = "beacon_user.get_account_insights.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get_account_insights(
            beacon_user_id="beacon_user_id",
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/account_insights/get", None, 1)


def test_beaconUser_get_account_insights_throws_unauthorized_error() -> None:
    """Test getAccountInsights endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "beacon_user.get_account_insights.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get_account_insights(
            beacon_user_id="beacon_user_id",
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beacon/user/account_insights/get", None, 1)


def test_beaconUser_get_account_insights_throws_too_many_requests_error() -> None:
    """Test getAccountInsights endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "beacon_user.get_account_insights.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get_account_insights(
            beacon_user_id="beacon_user_id",
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beacon/user/account_insights/get", None, 1)


def test_beaconUser_get_account_insights_throws_internal_server_error() -> None:
    """Test getAccountInsights endpoint error response (InternalServerError) with WireMock"""
    test_id = "beacon_user.get_account_insights.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get_account_insights(
            beacon_user_id="beacon_user_id",
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/account_insights/get", None, 1)


def test_beaconUser_get_account_insights_throws_client_request_error() -> None:
    """Test getAccountInsights endpoint error response (ClientRequestError) with WireMock"""
    test_id = "beacon_user.get_account_insights.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get_account_insights(
            beacon_user_id="beacon_user_id",
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beacon/user/account_insights/get", None, 1)


def test_beaconUser_get_account_insights_throws_server_error() -> None:
    """Test getAccountInsights endpoint error response (ServerError) with WireMock"""
    test_id = "beacon_user.get_account_insights.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.beacon_user.get_account_insights(
            beacon_user_id="beacon_user_id",
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beacon/user/account_insights/get", None, 1)
