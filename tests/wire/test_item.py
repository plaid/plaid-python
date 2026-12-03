import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_item_list_activity() -> None:
    """Test listActivity endpoint with WireMock"""
    test_id = "item.list_activity.0"
    client = get_client(test_id)
    client.item.list_activity()
    verify_request_count(test_id, "POST", "/item/activity/list", None, 1)


def test_item_list_activity_throws_bad_request_error() -> None:
    """Test listActivity endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.list_activity.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_activity()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/activity/list", None, 1)


def test_item_list_activity_throws_unauthorized_error() -> None:
    """Test listActivity endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.list_activity.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_activity()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/activity/list", None, 1)


def test_item_list_activity_throws_too_many_requests_error() -> None:
    """Test listActivity endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.list_activity.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_activity()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/activity/list", None, 1)


def test_item_list_activity_throws_internal_server_error() -> None:
    """Test listActivity endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.list_activity.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_activity()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/activity/list", None, 1)


def test_item_list_activity_throws_client_request_error() -> None:
    """Test listActivity endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.list_activity.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_activity()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/activity/list", None, 1)


def test_item_list_activity_throws_server_error() -> None:
    """Test listActivity endpoint error response (ServerError) with WireMock"""
    test_id = "item.list_activity.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_activity()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/activity/list", None, 1)


def test_item_list_applications() -> None:
    """Test listApplications endpoint with WireMock"""
    test_id = "item.list_applications.0"
    client = get_client(test_id)
    client.item.list_applications()
    verify_request_count(test_id, "POST", "/item/application/list", None, 1)


def test_item_list_applications_throws_bad_request_error() -> None:
    """Test listApplications endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.list_applications.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_applications()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/application/list", None, 1)


def test_item_list_applications_throws_unauthorized_error() -> None:
    """Test listApplications endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.list_applications.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_applications()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/application/list", None, 1)


def test_item_list_applications_throws_too_many_requests_error() -> None:
    """Test listApplications endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.list_applications.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_applications()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/application/list", None, 1)


def test_item_list_applications_throws_internal_server_error() -> None:
    """Test listApplications endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.list_applications.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_applications()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/application/list", None, 1)


def test_item_list_applications_throws_client_request_error() -> None:
    """Test listApplications endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.list_applications.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_applications()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/application/list", None, 1)


def test_item_list_applications_throws_server_error() -> None:
    """Test listApplications endpoint error response (ServerError) with WireMock"""
    test_id = "item.list_applications.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.list_applications()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/application/list", None, 1)


def test_item_unlink_application() -> None:
    """Test unlinkApplication endpoint with WireMock"""
    test_id = "item.unlink_application.0"
    client = get_client(test_id)
    client.item.unlink_application(
        access_token="access_token",
        application_id="application_id",
    )
    verify_request_count(test_id, "POST", "/item/application/unlink", None, 1)


def test_item_unlink_application_throws_bad_request_error() -> None:
    """Test unlinkApplication endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.unlink_application.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.unlink_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/application/unlink", None, 1)


def test_item_unlink_application_throws_unauthorized_error() -> None:
    """Test unlinkApplication endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.unlink_application.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.unlink_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/application/unlink", None, 1)


def test_item_unlink_application_throws_too_many_requests_error() -> None:
    """Test unlinkApplication endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.unlink_application.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.unlink_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/application/unlink", None, 1)


def test_item_unlink_application_throws_internal_server_error() -> None:
    """Test unlinkApplication endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.unlink_application.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.unlink_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/application/unlink", None, 1)


def test_item_unlink_application_throws_client_request_error() -> None:
    """Test unlinkApplication endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.unlink_application.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.unlink_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/application/unlink", None, 1)


def test_item_unlink_application_throws_server_error() -> None:
    """Test unlinkApplication endpoint error response (ServerError) with WireMock"""
    test_id = "item.unlink_application.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.unlink_application(
            access_token="access_token",
            application_id="application_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/application/unlink", None, 1)


def test_item_update_application_scopes() -> None:
    """Test updateApplicationScopes endpoint with WireMock"""
    test_id = "item.update_application_scopes.0"
    client = get_client(test_id)
    client.item.update_application_scopes(
        access_token="access_token",
        application_id="application_id",
        scopes={},
        context="ENROLLMENT",
    )
    verify_request_count(test_id, "POST", "/item/application/scopes/update", None, 1)


def test_item_update_application_scopes_throws_bad_request_error() -> None:
    """Test updateApplicationScopes endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.update_application_scopes.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_application_scopes(
            access_token="access_token",
            application_id="application_id",
            scopes={},
            context="ENROLLMENT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/application/scopes/update", None, 1)


def test_item_update_application_scopes_throws_unauthorized_error() -> None:
    """Test updateApplicationScopes endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.update_application_scopes.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_application_scopes(
            access_token="access_token",
            application_id="application_id",
            scopes={},
            context="ENROLLMENT",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/application/scopes/update", None, 1)


def test_item_update_application_scopes_throws_too_many_requests_error() -> None:
    """Test updateApplicationScopes endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.update_application_scopes.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_application_scopes(
            access_token="access_token",
            application_id="application_id",
            scopes={},
            context="ENROLLMENT",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/application/scopes/update", None, 1)


def test_item_update_application_scopes_throws_internal_server_error() -> None:
    """Test updateApplicationScopes endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.update_application_scopes.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_application_scopes(
            access_token="access_token",
            application_id="application_id",
            scopes={},
            context="ENROLLMENT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/application/scopes/update", None, 1)


def test_item_update_application_scopes_throws_client_request_error() -> None:
    """Test updateApplicationScopes endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.update_application_scopes.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_application_scopes(
            access_token="access_token",
            application_id="application_id",
            scopes={},
            context="ENROLLMENT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/application/scopes/update", None, 1)


def test_item_update_application_scopes_throws_server_error() -> None:
    """Test updateApplicationScopes endpoint error response (ServerError) with WireMock"""
    test_id = "item.update_application_scopes.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_application_scopes(
            access_token="access_token",
            application_id="application_id",
            scopes={},
            context="ENROLLMENT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/application/scopes/update", None, 1)


def test_item_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "item.get.0"
    client = get_client(test_id)
    client.item.get(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/item/get", None, 1)


def test_item_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/get", None, 1)


def test_item_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/get", None, 1)


def test_item_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/get", None, 1)


def test_item_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/get", None, 1)


def test_item_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/get", None, 1)


def test_item_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "item.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.get(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/get", None, 1)


def test_item_remove() -> None:
    """Test remove endpoint with WireMock"""
    test_id = "item.remove.0"
    client = get_client(test_id)
    client.item.remove(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/item/remove", None, 1)


def test_item_remove_throws_bad_request_error() -> None:
    """Test remove endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.remove.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.remove(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/remove", None, 1)


def test_item_remove_throws_unauthorized_error() -> None:
    """Test remove endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.remove.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.remove(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/remove", None, 1)


def test_item_remove_throws_too_many_requests_error() -> None:
    """Test remove endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.remove.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.remove(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/remove", None, 1)


def test_item_remove_throws_internal_server_error() -> None:
    """Test remove endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.remove.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.remove(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/remove", None, 1)


def test_item_remove_throws_client_request_error() -> None:
    """Test remove endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.remove.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.remove(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/remove", None, 1)


def test_item_remove_throws_server_error() -> None:
    """Test remove endpoint error response (ServerError) with WireMock"""
    test_id = "item.remove.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.remove(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/remove", None, 1)


def test_item_terminate_products() -> None:
    """Test terminateProducts endpoint with WireMock"""
    test_id = "item.terminate_products.0"
    client = get_client(test_id)
    client.item.terminate_products(
        access_token="access_token",
        reason_code="FRAUD_FIRST_PARTY",
    )
    verify_request_count(test_id, "POST", "/item/products/terminate", None, 1)


def test_item_terminate_products_throws_bad_request_error() -> None:
    """Test terminateProducts endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.terminate_products.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.terminate_products(
            access_token="access_token",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/products/terminate", None, 1)


def test_item_terminate_products_throws_unauthorized_error() -> None:
    """Test terminateProducts endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.terminate_products.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.terminate_products(
            access_token="access_token",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/products/terminate", None, 1)


def test_item_terminate_products_throws_too_many_requests_error() -> None:
    """Test terminateProducts endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.terminate_products.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.terminate_products(
            access_token="access_token",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/products/terminate", None, 1)


def test_item_terminate_products_throws_internal_server_error() -> None:
    """Test terminateProducts endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.terminate_products.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.terminate_products(
            access_token="access_token",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/products/terminate", None, 1)


def test_item_terminate_products_throws_client_request_error() -> None:
    """Test terminateProducts endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.terminate_products.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.terminate_products(
            access_token="access_token",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/products/terminate", None, 1)


def test_item_terminate_products_throws_server_error() -> None:
    """Test terminateProducts endpoint error response (ServerError) with WireMock"""
    test_id = "item.terminate_products.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.terminate_products(
            access_token="access_token",
            reason_code="FRAUD_FIRST_PARTY",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/products/terminate", None, 1)


def test_item_update_webhook() -> None:
    """Test updateWebhook endpoint with WireMock"""
    test_id = "item.update_webhook.0"
    client = get_client(test_id)
    client.item.update_webhook(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/item/webhook/update", None, 1)


def test_item_update_webhook_throws_bad_request_error() -> None:
    """Test updateWebhook endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.update_webhook.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_webhook(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/webhook/update", None, 1)


def test_item_update_webhook_throws_unauthorized_error() -> None:
    """Test updateWebhook endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.update_webhook.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_webhook(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/webhook/update", None, 1)


def test_item_update_webhook_throws_too_many_requests_error() -> None:
    """Test updateWebhook endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.update_webhook.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_webhook(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/webhook/update", None, 1)


def test_item_update_webhook_throws_internal_server_error() -> None:
    """Test updateWebhook endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.update_webhook.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_webhook(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/webhook/update", None, 1)


def test_item_update_webhook_throws_client_request_error() -> None:
    """Test updateWebhook endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.update_webhook.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_webhook(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/webhook/update", None, 1)


def test_item_update_webhook_throws_server_error() -> None:
    """Test updateWebhook endpoint error response (ServerError) with WireMock"""
    test_id = "item.update_webhook.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.update_webhook(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/webhook/update", None, 1)


def test_item_invalidate_access_token() -> None:
    """Test invalidateAccessToken endpoint with WireMock"""
    test_id = "item.invalidate_access_token.0"
    client = get_client(test_id)
    client.item.invalidate_access_token(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/item/access_token/invalidate", None, 1)


def test_item_invalidate_access_token_throws_bad_request_error() -> None:
    """Test invalidateAccessToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.invalidate_access_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.invalidate_access_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/access_token/invalidate", None, 1)


def test_item_invalidate_access_token_throws_unauthorized_error() -> None:
    """Test invalidateAccessToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.invalidate_access_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.invalidate_access_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/access_token/invalidate", None, 1)


def test_item_invalidate_access_token_throws_too_many_requests_error() -> None:
    """Test invalidateAccessToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.invalidate_access_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.invalidate_access_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/access_token/invalidate", None, 1)


def test_item_invalidate_access_token_throws_internal_server_error() -> None:
    """Test invalidateAccessToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.invalidate_access_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.invalidate_access_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/access_token/invalidate", None, 1)


def test_item_invalidate_access_token_throws_client_request_error() -> None:
    """Test invalidateAccessToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.invalidate_access_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.invalidate_access_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/access_token/invalidate", None, 1)


def test_item_invalidate_access_token_throws_server_error() -> None:
    """Test invalidateAccessToken endpoint error response (ServerError) with WireMock"""
    test_id = "item.invalidate_access_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.invalidate_access_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/access_token/invalidate", None, 1)


def test_item_exchange_public_token() -> None:
    """Test exchangePublicToken endpoint with WireMock"""
    test_id = "item.exchange_public_token.0"
    client = get_client(test_id)
    client.item.exchange_public_token(
        public_token="public_token",
    )
    verify_request_count(test_id, "POST", "/item/public_token/exchange", None, 1)


def test_item_exchange_public_token_throws_bad_request_error() -> None:
    """Test exchangePublicToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.exchange_public_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.exchange_public_token(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/public_token/exchange", None, 1)


def test_item_exchange_public_token_throws_unauthorized_error() -> None:
    """Test exchangePublicToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.exchange_public_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.exchange_public_token(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/public_token/exchange", None, 1)


def test_item_exchange_public_token_throws_too_many_requests_error() -> None:
    """Test exchangePublicToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.exchange_public_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.exchange_public_token(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/public_token/exchange", None, 1)


def test_item_exchange_public_token_throws_internal_server_error() -> None:
    """Test exchangePublicToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.exchange_public_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.exchange_public_token(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/public_token/exchange", None, 1)


def test_item_exchange_public_token_throws_client_request_error() -> None:
    """Test exchangePublicToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.exchange_public_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.exchange_public_token(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/public_token/exchange", None, 1)


def test_item_exchange_public_token_throws_server_error() -> None:
    """Test exchangePublicToken endpoint error response (ServerError) with WireMock"""
    test_id = "item.exchange_public_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.exchange_public_token(
            public_token="public_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/public_token/exchange", None, 1)


def test_item_create_public_token() -> None:
    """Test createPublicToken endpoint with WireMock"""
    test_id = "item.create_public_token.0"
    client = get_client(test_id)
    client.item.create_public_token(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/item/public_token/create", None, 1)


def test_item_create_public_token_throws_bad_request_error() -> None:
    """Test createPublicToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.create_public_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.create_public_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/public_token/create", None, 1)


def test_item_create_public_token_throws_unauthorized_error() -> None:
    """Test createPublicToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.create_public_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.create_public_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/public_token/create", None, 1)


def test_item_create_public_token_throws_too_many_requests_error() -> None:
    """Test createPublicToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.create_public_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.create_public_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/public_token/create", None, 1)


def test_item_create_public_token_throws_internal_server_error() -> None:
    """Test createPublicToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.create_public_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.create_public_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/public_token/create", None, 1)


def test_item_create_public_token_throws_client_request_error() -> None:
    """Test createPublicToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.create_public_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.create_public_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/public_token/create", None, 1)


def test_item_create_public_token_throws_server_error() -> None:
    """Test createPublicToken endpoint error response (ServerError) with WireMock"""
    test_id = "item.create_public_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.create_public_token(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/public_token/create", None, 1)


def test_item_import_() -> None:
    """Test import endpoint with WireMock"""
    test_id = "item.import_.0"
    client = get_client(test_id)
    client.item.import_(
        user_auth={"user_id": "user_id"},
    )
    verify_request_count(test_id, "POST", "/item/import", None, 1)


def test_item_import__throws_bad_request_error() -> None:
    """Test import endpoint error response (BadRequestError) with WireMock"""
    test_id = "item.import_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.import_(
            user_auth={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/import", None, 1)


def test_item_import__throws_unauthorized_error() -> None:
    """Test import endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "item.import_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.import_(
            user_auth={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/item/import", None, 1)


def test_item_import__throws_too_many_requests_error() -> None:
    """Test import endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "item.import_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.import_(
            user_auth={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/item/import", None, 1)


def test_item_import__throws_internal_server_error() -> None:
    """Test import endpoint error response (InternalServerError) with WireMock"""
    test_id = "item.import_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.import_(
            user_auth={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/import", None, 1)


def test_item_import__throws_client_request_error() -> None:
    """Test import endpoint error response (ClientRequestError) with WireMock"""
    test_id = "item.import_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.import_(
            user_auth={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/item/import", None, 1)


def test_item_import__throws_server_error() -> None:
    """Test import endpoint error response (ServerError) with WireMock"""
    test_id = "item.import_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.item.import_(
            user_auth={"user_id": "user_id"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/item/import", None, 1)
