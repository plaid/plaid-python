import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_servicing_subscription_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "servicing.subscription.create.0"
    client = get_client(test_id)
    client.servicing.subscription.create(
        user_id="user_id",
        scope="PLAID_NETWORK",
        products=[{"product": "cra_base_report", "version": "version"}],
    )
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/create", None, 1)


def test_servicing_subscription_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "servicing.subscription.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.create(
            user_id="user_id",
            scope="PLAID_NETWORK",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/create", None, 1)


def test_servicing_subscription_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "servicing.subscription.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.create(
            user_id="user_id",
            scope="PLAID_NETWORK",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/create", None, 1)


def test_servicing_subscription_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "servicing.subscription.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.create(
            user_id="user_id",
            scope="PLAID_NETWORK",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/create", None, 1)


def test_servicing_subscription_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "servicing.subscription.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.create(
            user_id="user_id",
            scope="PLAID_NETWORK",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/create", None, 1)


def test_servicing_subscription_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "servicing.subscription.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.create(
            user_id="user_id",
            scope="PLAID_NETWORK",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/create", None, 1)


def test_servicing_subscription_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "servicing.subscription.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.create(
            user_id="user_id",
            scope="PLAID_NETWORK",
            products=[
                {"product": "cra_base_report", "version": "version"},
                {"product": "cra_base_report", "version": "version"},
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/create", None, 1)


def test_servicing_subscription_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "servicing.subscription.delete.0"
    client = get_client(test_id)
    client.servicing.subscription.delete(
        subscription_id="subscription_id",
    )
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/delete", None, 1)


def test_servicing_subscription_delete_throws_bad_request_error() -> None:
    """Test delete endpoint error response (BadRequestError) with WireMock"""
    test_id = "servicing.subscription.delete.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.delete(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/delete", None, 1)


def test_servicing_subscription_delete_throws_unauthorized_error() -> None:
    """Test delete endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "servicing.subscription.delete.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.delete(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/delete", None, 1)


def test_servicing_subscription_delete_throws_too_many_requests_error() -> None:
    """Test delete endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "servicing.subscription.delete.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.delete(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/delete", None, 1)


def test_servicing_subscription_delete_throws_internal_server_error() -> None:
    """Test delete endpoint error response (InternalServerError) with WireMock"""
    test_id = "servicing.subscription.delete.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.delete(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/delete", None, 1)


def test_servicing_subscription_delete_throws_client_request_error() -> None:
    """Test delete endpoint error response (ClientRequestError) with WireMock"""
    test_id = "servicing.subscription.delete.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.delete(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/delete", None, 1)


def test_servicing_subscription_delete_throws_server_error() -> None:
    """Test delete endpoint error response (ServerError) with WireMock"""
    test_id = "servicing.subscription.delete.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.delete(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/delete", None, 1)


def test_servicing_subscription_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "servicing.subscription.get.0"
    client = get_client(test_id)
    client.servicing.subscription.get(
        subscription_id="subscription_id",
    )
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/get", None, 1)


def test_servicing_subscription_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "servicing.subscription.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.get(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/get", None, 1)


def test_servicing_subscription_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "servicing.subscription.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.get(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/get", None, 1)


def test_servicing_subscription_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "servicing.subscription.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.get(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/get", None, 1)


def test_servicing_subscription_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "servicing.subscription.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.get(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/get", None, 1)


def test_servicing_subscription_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "servicing.subscription.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.get(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/get", None, 1)


def test_servicing_subscription_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "servicing.subscription.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.get(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/get", None, 1)


def test_servicing_subscription_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "servicing.subscription.list_.0"
    client = get_client(test_id)
    client.servicing.subscription.list(
        user_id="user_id",
    )
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/list", None, 1)


def test_servicing_subscription_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "servicing.subscription.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/list", None, 1)


def test_servicing_subscription_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "servicing.subscription.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/list", None, 1)


def test_servicing_subscription_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "servicing.subscription.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/list", None, 1)


def test_servicing_subscription_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "servicing.subscription.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/list", None, 1)


def test_servicing_subscription_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "servicing.subscription.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/list", None, 1)


def test_servicing_subscription_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "servicing.subscription.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.list(
            user_id="user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/list", None, 1)


def test_servicing_subscription_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "servicing.subscription.update.0"
    client = get_client(test_id)
    client.servicing.subscription.update(
        subscription_id="subscription_id",
    )
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/update", None, 1)


def test_servicing_subscription_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "servicing.subscription.update.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.update(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/update", None, 1)


def test_servicing_subscription_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "servicing.subscription.update.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.update(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/update", None, 1)


def test_servicing_subscription_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "servicing.subscription.update.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.update(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/update", None, 1)


def test_servicing_subscription_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "servicing.subscription.update.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.update(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/update", None, 1)


def test_servicing_subscription_update_throws_client_request_error() -> None:
    """Test update endpoint error response (ClientRequestError) with WireMock"""
    test_id = "servicing.subscription.update.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.update(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/update", None, 1)


def test_servicing_subscription_update_throws_server_error() -> None:
    """Test update endpoint error response (ServerError) with WireMock"""
    test_id = "servicing.subscription.update.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.servicing.subscription.update(
            subscription_id="subscription_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/servicing/subscription/update", None, 1)
