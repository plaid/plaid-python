import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_issues_get_v1() -> None:
    """Test getV1 endpoint with WireMock"""
    test_id = "issues.get_v1.0"
    client = get_client(test_id)
    client.issues.get_v1(
        issue_id="issue_id",
    )
    verify_request_count(test_id, "POST", "/beta/issues/v1/get", None, 1)


def test_issues_get_v1_throws_bad_request_error() -> None:
    """Test getV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "issues.get_v1.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/get", None, 1)


def test_issues_get_v1_throws_unauthorized_error() -> None:
    """Test getV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "issues.get_v1.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/issues/v1/get", None, 1)


def test_issues_get_v1_throws_too_many_requests_error() -> None:
    """Test getV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "issues.get_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/issues/v1/get", None, 1)


def test_issues_get_v1_throws_internal_server_error() -> None:
    """Test getV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "issues.get_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/get", None, 1)


def test_issues_get_v1_throws_client_request_error() -> None:
    """Test getV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "issues.get_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/get", None, 1)


def test_issues_get_v1_throws_server_error() -> None:
    """Test getV1 endpoint error response (ServerError) with WireMock"""
    test_id = "issues.get_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/get", None, 1)


def test_issues_list_v1() -> None:
    """Test listV1 endpoint with WireMock"""
    test_id = "issues.list_v1.0"
    client = get_client(test_id)
    client.issues.list_v1(
        institution_id="institution_id",
    )
    verify_request_count(test_id, "POST", "/beta/issues/v1/list", None, 1)


def test_issues_list_v1_throws_bad_request_error() -> None:
    """Test listV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "issues.list_v1.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.list_v1(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/list", None, 1)


def test_issues_list_v1_throws_unauthorized_error() -> None:
    """Test listV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "issues.list_v1.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.list_v1(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/issues/v1/list", None, 1)


def test_issues_list_v1_throws_too_many_requests_error() -> None:
    """Test listV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "issues.list_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.list_v1(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/issues/v1/list", None, 1)


def test_issues_list_v1_throws_internal_server_error() -> None:
    """Test listV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "issues.list_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.list_v1(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/list", None, 1)


def test_issues_list_v1_throws_client_request_error() -> None:
    """Test listV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "issues.list_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.list_v1(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/list", None, 1)


def test_issues_list_v1_throws_server_error() -> None:
    """Test listV1 endpoint error response (ServerError) with WireMock"""
    test_id = "issues.list_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.list_v1(
            institution_id="institution_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/list", None, 1)


def test_issues_get_incidents_v1() -> None:
    """Test getIncidentsV1 endpoint with WireMock"""
    test_id = "issues.get_incidents_v1.0"
    client = get_client(test_id)
    client.issues.get_incidents_v1(
        incident_id="incident_id",
    )
    verify_request_count(test_id, "POST", "/beta/incidents/v1/get", None, 1)


def test_issues_get_incidents_v1_throws_bad_request_error() -> None:
    """Test getIncidentsV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "issues.get_incidents_v1.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_incidents_v1(
            incident_id="incident_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/incidents/v1/get", None, 1)


def test_issues_get_incidents_v1_throws_unauthorized_error() -> None:
    """Test getIncidentsV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "issues.get_incidents_v1.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_incidents_v1(
            incident_id="incident_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/incidents/v1/get", None, 1)


def test_issues_get_incidents_v1_throws_too_many_requests_error() -> None:
    """Test getIncidentsV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "issues.get_incidents_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_incidents_v1(
            incident_id="incident_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/incidents/v1/get", None, 1)


def test_issues_get_incidents_v1_throws_internal_server_error() -> None:
    """Test getIncidentsV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "issues.get_incidents_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_incidents_v1(
            incident_id="incident_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/incidents/v1/get", None, 1)


def test_issues_get_incidents_v1_throws_client_request_error() -> None:
    """Test getIncidentsV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "issues.get_incidents_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_incidents_v1(
            incident_id="incident_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/incidents/v1/get", None, 1)


def test_issues_get_incidents_v1_throws_server_error() -> None:
    """Test getIncidentsV1 endpoint error response (ServerError) with WireMock"""
    test_id = "issues.get_incidents_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get_incidents_v1(
            incident_id="incident_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/incidents/v1/get", None, 1)


def test_issues_match_v1() -> None:
    """Test matchV1 endpoint with WireMock"""
    test_id = "issues.match_v1.0"
    client = get_client(test_id)
    client.issues.match_v1(
        identifier_type="ITEM_ID",
        identifier="identifier",
    )
    verify_request_count(test_id, "POST", "/beta/issues/v1/match", None, 1)


def test_issues_match_v1_incident_and_announcement() -> None:
    """Test matchV1 endpoint (incident-and-announcement example) with WireMock"""
    test_id = "issues.match_v1.1"
    client = get_client(test_id)
    client.issues.match_v1(
        identifier_type="ITEM_ID",
        identifier="identifier",
    )
    verify_request_count(test_id, "POST", "/beta/issues/v1/match", None, 1)


def test_issues_match_v1_planned_maintenance() -> None:
    """Test matchV1 endpoint (planned-maintenance example) with WireMock"""
    test_id = "issues.match_v1.2"
    client = get_client(test_id)
    client.issues.match_v1(
        identifier_type="ITEM_ID",
        identifier="identifier",
    )
    verify_request_count(test_id, "POST", "/beta/issues/v1/match", None, 1)


def test_issues_match_v1_throws_bad_request_error() -> None:
    """Test matchV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "issues.match_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.match_v1(
            identifier_type="ITEM_ID",
            identifier="identifier",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/match", None, 1)


def test_issues_match_v1_throws_unauthorized_error() -> None:
    """Test matchV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "issues.match_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.match_v1(
            identifier_type="ITEM_ID",
            identifier="identifier",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/issues/v1/match", None, 1)


def test_issues_match_v1_throws_too_many_requests_error() -> None:
    """Test matchV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "issues.match_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.match_v1(
            identifier_type="ITEM_ID",
            identifier="identifier",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/issues/v1/match", None, 1)


def test_issues_match_v1_throws_internal_server_error() -> None:
    """Test matchV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "issues.match_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.match_v1(
            identifier_type="ITEM_ID",
            identifier="identifier",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/match", None, 1)


def test_issues_match_v1_throws_client_request_error() -> None:
    """Test matchV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "issues.match_v1.7"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.match_v1(
            identifier_type="ITEM_ID",
            identifier="identifier",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/match", None, 1)


def test_issues_match_v1_throws_server_error() -> None:
    """Test matchV1 endpoint error response (ServerError) with WireMock"""
    test_id = "issues.match_v1.8"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.match_v1(
            identifier_type="ITEM_ID",
            identifier="identifier",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/match", None, 1)


def test_issues_subscribe_v1() -> None:
    """Test subscribeV1 endpoint with WireMock"""
    test_id = "issues.subscribe_v1.0"
    client = get_client(test_id)
    client.issues.subscribe_v1(
        issue_id="issue_id",
        webhook="webhook",
    )
    verify_request_count(test_id, "POST", "/beta/issues/v1/subscribe", None, 1)


def test_issues_subscribe_v1_throws_bad_request_error() -> None:
    """Test subscribeV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "issues.subscribe_v1.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe_v1(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/subscribe", None, 1)


def test_issues_subscribe_v1_throws_unauthorized_error() -> None:
    """Test subscribeV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "issues.subscribe_v1.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe_v1(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/issues/v1/subscribe", None, 1)


def test_issues_subscribe_v1_throws_too_many_requests_error() -> None:
    """Test subscribeV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "issues.subscribe_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe_v1(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/issues/v1/subscribe", None, 1)


def test_issues_subscribe_v1_throws_internal_server_error() -> None:
    """Test subscribeV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "issues.subscribe_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe_v1(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/subscribe", None, 1)


def test_issues_subscribe_v1_throws_client_request_error() -> None:
    """Test subscribeV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "issues.subscribe_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe_v1(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/subscribe", None, 1)


def test_issues_subscribe_v1_throws_server_error() -> None:
    """Test subscribeV1 endpoint error response (ServerError) with WireMock"""
    test_id = "issues.subscribe_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe_v1(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/subscribe", None, 1)


def test_issues_unsubscribe_v1() -> None:
    """Test unsubscribeV1 endpoint with WireMock"""
    test_id = "issues.unsubscribe_v1.0"
    client = get_client(test_id)
    client.issues.unsubscribe_v1(
        issue_id="issue_id",
    )
    verify_request_count(test_id, "POST", "/beta/issues/v1/unsubscribe", None, 1)


def test_issues_unsubscribe_v1_throws_bad_request_error() -> None:
    """Test unsubscribeV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "issues.unsubscribe_v1.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.unsubscribe_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/unsubscribe", None, 1)


def test_issues_unsubscribe_v1_throws_unauthorized_error() -> None:
    """Test unsubscribeV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "issues.unsubscribe_v1.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.unsubscribe_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/issues/v1/unsubscribe", None, 1)


def test_issues_unsubscribe_v1_throws_too_many_requests_error() -> None:
    """Test unsubscribeV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "issues.unsubscribe_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.unsubscribe_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/issues/v1/unsubscribe", None, 1)


def test_issues_unsubscribe_v1_throws_internal_server_error() -> None:
    """Test unsubscribeV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "issues.unsubscribe_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.unsubscribe_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/unsubscribe", None, 1)


def test_issues_unsubscribe_v1_throws_client_request_error() -> None:
    """Test unsubscribeV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "issues.unsubscribe_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.unsubscribe_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/issues/v1/unsubscribe", None, 1)


def test_issues_unsubscribe_v1_throws_server_error() -> None:
    """Test unsubscribeV1 endpoint error response (ServerError) with WireMock"""
    test_id = "issues.unsubscribe_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.unsubscribe_v1(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/issues/v1/unsubscribe", None, 1)


def test_issues_search() -> None:
    """Test search endpoint with WireMock"""
    test_id = "issues.search.0"
    client = get_client(test_id)
    client.issues.search()
    verify_request_count(test_id, "POST", "/issues/search", None, 1)


def test_issues_search_throws_bad_request_error() -> None:
    """Test search endpoint error response (BadRequestError) with WireMock"""
    test_id = "issues.search.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.search()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/issues/search", None, 1)


def test_issues_search_throws_unauthorized_error() -> None:
    """Test search endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "issues.search.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.search()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/issues/search", None, 1)


def test_issues_search_throws_too_many_requests_error() -> None:
    """Test search endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "issues.search.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.search()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/issues/search", None, 1)


def test_issues_search_throws_internal_server_error() -> None:
    """Test search endpoint error response (InternalServerError) with WireMock"""
    test_id = "issues.search.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.search()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/issues/search", None, 1)


def test_issues_search_throws_client_request_error() -> None:
    """Test search endpoint error response (ClientRequestError) with WireMock"""
    test_id = "issues.search.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.search()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/issues/search", None, 1)


def test_issues_search_throws_server_error() -> None:
    """Test search endpoint error response (ServerError) with WireMock"""
    test_id = "issues.search.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.search()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/issues/search", None, 1)


def test_issues_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "issues.get.0"
    client = get_client(test_id)
    client.issues.get(
        issue_id="issue_id",
    )
    verify_request_count(test_id, "POST", "/issues/get", None, 1)


def test_issues_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "issues.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/issues/get", None, 1)


def test_issues_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "issues.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/issues/get", None, 1)


def test_issues_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "issues.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/issues/get", None, 1)


def test_issues_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "issues.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/issues/get", None, 1)


def test_issues_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "issues.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/issues/get", None, 1)


def test_issues_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "issues.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.get(
            issue_id="issue_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/issues/get", None, 1)


def test_issues_subscribe() -> None:
    """Test subscribe endpoint with WireMock"""
    test_id = "issues.subscribe.0"
    client = get_client(test_id)
    client.issues.subscribe(
        issue_id="issue_id",
        webhook="webhook",
    )
    verify_request_count(test_id, "POST", "/issues/subscribe", None, 1)


def test_issues_subscribe_throws_bad_request_error() -> None:
    """Test subscribe endpoint error response (BadRequestError) with WireMock"""
    test_id = "issues.subscribe.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/issues/subscribe", None, 1)


def test_issues_subscribe_throws_unauthorized_error() -> None:
    """Test subscribe endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "issues.subscribe.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/issues/subscribe", None, 1)


def test_issues_subscribe_throws_too_many_requests_error() -> None:
    """Test subscribe endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "issues.subscribe.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/issues/subscribe", None, 1)


def test_issues_subscribe_throws_internal_server_error() -> None:
    """Test subscribe endpoint error response (InternalServerError) with WireMock"""
    test_id = "issues.subscribe.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/issues/subscribe", None, 1)


def test_issues_subscribe_throws_client_request_error() -> None:
    """Test subscribe endpoint error response (ClientRequestError) with WireMock"""
    test_id = "issues.subscribe.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/issues/subscribe", None, 1)


def test_issues_subscribe_throws_server_error() -> None:
    """Test subscribe endpoint error response (ServerError) with WireMock"""
    test_id = "issues.subscribe.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.issues.subscribe(
            issue_id="issue_id",
            webhook="webhook",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/issues/subscribe", None, 1)
