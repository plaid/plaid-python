import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transactions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "transactions.get.0"
    client = get_client(test_id)
    client.transactions.get(
        access_token="access_token",
        start_date=datetime.date.fromisoformat("2023-01-15"),
        end_date=datetime.date.fromisoformat("2023-01-15"),
    )
    verify_request_count(test_id, "POST", "/transactions/get", None, 1)


def test_transactions_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "transactions.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/get", None, 1)


def test_transactions_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transactions.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transactions/get", None, 1)


def test_transactions_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transactions.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transactions/get", None, 1)


def test_transactions_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "transactions.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/get", None, 1)


def test_transactions_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transactions.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/get", None, 1)


def test_transactions_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "transactions.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get(
            access_token="access_token",
            start_date=datetime.date.fromisoformat("2023-01-15"),
            end_date=datetime.date.fromisoformat("2023-01-15"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/get", None, 1)


def test_transactions_refresh() -> None:
    """Test refresh endpoint with WireMock"""
    test_id = "transactions.refresh.0"
    client = get_client(test_id)
    client.transactions.refresh(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/transactions/refresh", None, 1)


def test_transactions_refresh_throws_bad_request_error() -> None:
    """Test refresh endpoint error response (BadRequestError) with WireMock"""
    test_id = "transactions.refresh.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/refresh", None, 1)


def test_transactions_refresh_throws_unauthorized_error() -> None:
    """Test refresh endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transactions.refresh.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transactions/refresh", None, 1)


def test_transactions_refresh_throws_too_many_requests_error() -> None:
    """Test refresh endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transactions.refresh.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transactions/refresh", None, 1)


def test_transactions_refresh_throws_internal_server_error() -> None:
    """Test refresh endpoint error response (InternalServerError) with WireMock"""
    test_id = "transactions.refresh.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/refresh", None, 1)


def test_transactions_refresh_throws_client_request_error() -> None:
    """Test refresh endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transactions.refresh.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/refresh", None, 1)


def test_transactions_refresh_throws_server_error() -> None:
    """Test refresh endpoint error response (ServerError) with WireMock"""
    test_id = "transactions.refresh.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.refresh(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/refresh", None, 1)


def test_transactions_get_recurring() -> None:
    """Test getRecurring endpoint with WireMock"""
    test_id = "transactions.get_recurring.0"
    client = get_client(test_id)
    client.transactions.get_recurring(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/transactions/recurring/get", None, 1)


def test_transactions_get_recurring_throws_bad_request_error() -> None:
    """Test getRecurring endpoint error response (BadRequestError) with WireMock"""
    test_id = "transactions.get_recurring.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_recurring(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/recurring/get", None, 1)


def test_transactions_get_recurring_throws_unauthorized_error() -> None:
    """Test getRecurring endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transactions.get_recurring.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_recurring(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transactions/recurring/get", None, 1)


def test_transactions_get_recurring_throws_too_many_requests_error() -> None:
    """Test getRecurring endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transactions.get_recurring.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_recurring(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transactions/recurring/get", None, 1)


def test_transactions_get_recurring_throws_internal_server_error() -> None:
    """Test getRecurring endpoint error response (InternalServerError) with WireMock"""
    test_id = "transactions.get_recurring.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_recurring(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/recurring/get", None, 1)


def test_transactions_get_recurring_throws_client_request_error() -> None:
    """Test getRecurring endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transactions.get_recurring.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_recurring(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/recurring/get", None, 1)


def test_transactions_get_recurring_throws_server_error() -> None:
    """Test getRecurring endpoint error response (ServerError) with WireMock"""
    test_id = "transactions.get_recurring.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_recurring(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/recurring/get", None, 1)


def test_transactions_sync() -> None:
    """Test sync endpoint with WireMock"""
    test_id = "transactions.sync.0"
    client = get_client(test_id)
    client.transactions.sync(
        access_token="access_token",
    )
    verify_request_count(test_id, "POST", "/transactions/sync", None, 1)


def test_transactions_sync_throws_bad_request_error() -> None:
    """Test sync endpoint error response (BadRequestError) with WireMock"""
    test_id = "transactions.sync.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.sync(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/sync", None, 1)


def test_transactions_sync_throws_unauthorized_error() -> None:
    """Test sync endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transactions.sync.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.sync(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transactions/sync", None, 1)


def test_transactions_sync_throws_too_many_requests_error() -> None:
    """Test sync endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transactions.sync.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.sync(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transactions/sync", None, 1)


def test_transactions_sync_throws_internal_server_error() -> None:
    """Test sync endpoint error response (InternalServerError) with WireMock"""
    test_id = "transactions.sync.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.sync(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/sync", None, 1)


def test_transactions_sync_throws_client_request_error() -> None:
    """Test sync endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transactions.sync.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.sync(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/sync", None, 1)


def test_transactions_sync_throws_server_error() -> None:
    """Test sync endpoint error response (ServerError) with WireMock"""
    test_id = "transactions.sync.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.sync(
            access_token="access_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/sync", None, 1)


def test_transactions_enrich() -> None:
    """Test enrich endpoint with WireMock"""
    test_id = "transactions.enrich.0"
    client = get_client(test_id)
    client.transactions.enrich(
        account_type="account_type",
        transactions=[
            {
                "id": "id",
                "description": "description",
                "amount": 1.1,
                "direction": "INFLOW",
                "iso_currency_code": "iso_currency_code",
            }
        ],
    )
    verify_request_count(test_id, "POST", "/transactions/enrich", None, 1)


def test_transactions_enrich_throws_bad_request_error() -> None:
    """Test enrich endpoint error response (BadRequestError) with WireMock"""
    test_id = "transactions.enrich.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.enrich(
            account_type="account_type",
            transactions=[
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/enrich", None, 1)


def test_transactions_enrich_throws_unauthorized_error() -> None:
    """Test enrich endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transactions.enrich.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.enrich(
            account_type="account_type",
            transactions=[
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
            ],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transactions/enrich", None, 1)


def test_transactions_enrich_throws_too_many_requests_error() -> None:
    """Test enrich endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transactions.enrich.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.enrich(
            account_type="account_type",
            transactions=[
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
            ],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transactions/enrich", None, 1)


def test_transactions_enrich_throws_internal_server_error() -> None:
    """Test enrich endpoint error response (InternalServerError) with WireMock"""
    test_id = "transactions.enrich.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.enrich(
            account_type="account_type",
            transactions=[
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/enrich", None, 1)


def test_transactions_enrich_throws_client_request_error() -> None:
    """Test enrich endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transactions.enrich.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.enrich(
            account_type="account_type",
            transactions=[
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transactions/enrich", None, 1)


def test_transactions_enrich_throws_server_error() -> None:
    """Test enrich endpoint error response (ServerError) with WireMock"""
    test_id = "transactions.enrich.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.enrich(
            account_type="account_type",
            transactions=[
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
                {
                    "id": "id",
                    "description": "description",
                    "amount": 1.1,
                    "direction": "INFLOW",
                    "iso_currency_code": "iso_currency_code",
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transactions/enrich", None, 1)


def test_transactions_create_rule() -> None:
    """Test createRule endpoint with WireMock"""
    test_id = "transactions.create_rule.0"
    client = get_client(test_id)
    client.transactions.create_rule(
        client_user_id="your-client-user-id",
        pfc_primary_category="FOOD_AND_DRINK",
        pfc_detailed_category="FOOD_AND_DRINK_FAST_FOOD",
        rule_details={"field": "MERCHANT_NAME", "type": "SUBSTRING_MATCH", "query": "Burger Shack"},
    )
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/create", None, 1)


def test_transactions_create_rule_throws_bad_request_error() -> None:
    """Test createRule endpoint error response (BadRequestError) with WireMock"""
    test_id = "transactions.create_rule.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.create_rule(
            client_user_id="client_user_id",
            pfc_primary_category="pfc_primary_category",
            pfc_detailed_category="pfc_detailed_category",
            rule_details={"field": "TRANSACTION_ID", "type": "EXACT_MATCH", "query": "query"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/create", None, 1)


def test_transactions_create_rule_throws_unauthorized_error() -> None:
    """Test createRule endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transactions.create_rule.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.create_rule(
            client_user_id="client_user_id",
            pfc_primary_category="pfc_primary_category",
            pfc_detailed_category="pfc_detailed_category",
            rule_details={"field": "TRANSACTION_ID", "type": "EXACT_MATCH", "query": "query"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/create", None, 1)


def test_transactions_create_rule_throws_too_many_requests_error() -> None:
    """Test createRule endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transactions.create_rule.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.create_rule(
            client_user_id="client_user_id",
            pfc_primary_category="pfc_primary_category",
            pfc_detailed_category="pfc_detailed_category",
            rule_details={"field": "TRANSACTION_ID", "type": "EXACT_MATCH", "query": "query"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/create", None, 1)


def test_transactions_create_rule_throws_internal_server_error() -> None:
    """Test createRule endpoint error response (InternalServerError) with WireMock"""
    test_id = "transactions.create_rule.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.create_rule(
            client_user_id="client_user_id",
            pfc_primary_category="pfc_primary_category",
            pfc_detailed_category="pfc_detailed_category",
            rule_details={"field": "TRANSACTION_ID", "type": "EXACT_MATCH", "query": "query"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/create", None, 1)


def test_transactions_create_rule_throws_client_request_error() -> None:
    """Test createRule endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transactions.create_rule.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.create_rule(
            client_user_id="client_user_id",
            pfc_primary_category="pfc_primary_category",
            pfc_detailed_category="pfc_detailed_category",
            rule_details={"field": "TRANSACTION_ID", "type": "EXACT_MATCH", "query": "query"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/create", None, 1)


def test_transactions_create_rule_throws_server_error() -> None:
    """Test createRule endpoint error response (ServerError) with WireMock"""
    test_id = "transactions.create_rule.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.create_rule(
            client_user_id="client_user_id",
            pfc_primary_category="pfc_primary_category",
            pfc_detailed_category="pfc_detailed_category",
            rule_details={"field": "TRANSACTION_ID", "type": "EXACT_MATCH", "query": "query"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/create", None, 1)


def test_transactions_list_rules() -> None:
    """Test listRules endpoint with WireMock"""
    test_id = "transactions.list_rules.0"
    client = get_client(test_id)
    client.transactions.list_rules(
        client_user_id="your-client-user-id",
    )
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/list", None, 1)


def test_transactions_list_rules_throws_bad_request_error() -> None:
    """Test listRules endpoint error response (BadRequestError) with WireMock"""
    test_id = "transactions.list_rules.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.list_rules(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/list", None, 1)


def test_transactions_list_rules_throws_unauthorized_error() -> None:
    """Test listRules endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transactions.list_rules.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.list_rules(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/list", None, 1)


def test_transactions_list_rules_throws_too_many_requests_error() -> None:
    """Test listRules endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transactions.list_rules.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.list_rules(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/list", None, 1)


def test_transactions_list_rules_throws_internal_server_error() -> None:
    """Test listRules endpoint error response (InternalServerError) with WireMock"""
    test_id = "transactions.list_rules.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.list_rules(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/list", None, 1)


def test_transactions_list_rules_throws_client_request_error() -> None:
    """Test listRules endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transactions.list_rules.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.list_rules(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/list", None, 1)


def test_transactions_list_rules_throws_server_error() -> None:
    """Test listRules endpoint error response (ServerError) with WireMock"""
    test_id = "transactions.list_rules.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.list_rules(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/list", None, 1)


def test_transactions_remove_rule() -> None:
    """Test removeRule endpoint with WireMock"""
    test_id = "transactions.remove_rule.0"
    client = get_client(test_id)
    client.transactions.remove_rule(
        client_user_id="your-client-user-id",
        rule_id="eVBnVMp7zdTJLkRNr33Rs6zr7KNJqBF",
    )
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/remove", None, 1)


def test_transactions_remove_rule_throws_bad_request_error() -> None:
    """Test removeRule endpoint error response (BadRequestError) with WireMock"""
    test_id = "transactions.remove_rule.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.remove_rule(
            client_user_id="client_user_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/remove", None, 1)


def test_transactions_remove_rule_throws_unauthorized_error() -> None:
    """Test removeRule endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transactions.remove_rule.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.remove_rule(
            client_user_id="client_user_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/remove", None, 1)


def test_transactions_remove_rule_throws_too_many_requests_error() -> None:
    """Test removeRule endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transactions.remove_rule.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.remove_rule(
            client_user_id="client_user_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/remove", None, 1)


def test_transactions_remove_rule_throws_internal_server_error() -> None:
    """Test removeRule endpoint error response (InternalServerError) with WireMock"""
    test_id = "transactions.remove_rule.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.remove_rule(
            client_user_id="client_user_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/remove", None, 1)


def test_transactions_remove_rule_throws_client_request_error() -> None:
    """Test removeRule endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transactions.remove_rule.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.remove_rule(
            client_user_id="client_user_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/remove", None, 1)


def test_transactions_remove_rule_throws_server_error() -> None:
    """Test removeRule endpoint error response (ServerError) with WireMock"""
    test_id = "transactions.remove_rule.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.remove_rule(
            client_user_id="client_user_id",
            rule_id="rule_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/transactions/rules/v1/remove", None, 1)


def test_transactions_get_user_insights() -> None:
    """Test getUserInsights endpoint with WireMock"""
    test_id = "transactions.get_user_insights.0"
    client = get_client(test_id)
    client.transactions.get_user_insights(
        client_user_id="client_user_id",
    )
    verify_request_count(test_id, "POST", "/beta/transactions/user_insights/v1/get", None, 1)


def test_transactions_get_user_insights_throws_bad_request_error() -> None:
    """Test getUserInsights endpoint error response (BadRequestError) with WireMock"""
    test_id = "transactions.get_user_insights.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_user_insights(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/transactions/user_insights/v1/get", None, 1)


def test_transactions_get_user_insights_throws_unauthorized_error() -> None:
    """Test getUserInsights endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transactions.get_user_insights.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_user_insights(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/transactions/user_insights/v1/get", None, 1)


def test_transactions_get_user_insights_throws_too_many_requests_error() -> None:
    """Test getUserInsights endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transactions.get_user_insights.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_user_insights(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/transactions/user_insights/v1/get", None, 1)


def test_transactions_get_user_insights_throws_internal_server_error() -> None:
    """Test getUserInsights endpoint error response (InternalServerError) with WireMock"""
    test_id = "transactions.get_user_insights.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_user_insights(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/transactions/user_insights/v1/get", None, 1)


def test_transactions_get_user_insights_throws_client_request_error() -> None:
    """Test getUserInsights endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transactions.get_user_insights.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_user_insights(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/transactions/user_insights/v1/get", None, 1)


def test_transactions_get_user_insights_throws_server_error() -> None:
    """Test getUserInsights endpoint error response (ServerError) with WireMock"""
    test_id = "transactions.get_user_insights.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transactions.get_user_insights(
            client_user_id="client_user_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/transactions/user_insights/v1/get", None, 1)
