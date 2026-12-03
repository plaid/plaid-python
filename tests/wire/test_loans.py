import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_loans_register_applications() -> None:
    """Test registerApplications endpoint with WireMock"""
    test_id = "loans.register_applications.0"
    client = get_client(test_id)
    client.loans.register_applications(
        applications=[
            {"user_token": "user_token", "application_id": "application_id", "type": "PERSONAL", "decision": "APPROVED"}
        ],
    )
    verify_request_count(test_id, "POST", "/cra/loans/applications/register", None, 1)


def test_loans_register_applications_throws_bad_request_error() -> None:
    """Test registerApplications endpoint error response (BadRequestError) with WireMock"""
    test_id = "loans.register_applications.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register_applications(
            applications=[
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/loans/applications/register", None, 1)


def test_loans_register_applications_throws_unauthorized_error() -> None:
    """Test registerApplications endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "loans.register_applications.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register_applications(
            applications=[
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
            ],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/loans/applications/register", None, 1)


def test_loans_register_applications_throws_too_many_requests_error() -> None:
    """Test registerApplications endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "loans.register_applications.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register_applications(
            applications=[
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
            ],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/loans/applications/register", None, 1)


def test_loans_register_applications_throws_internal_server_error() -> None:
    """Test registerApplications endpoint error response (InternalServerError) with WireMock"""
    test_id = "loans.register_applications.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register_applications(
            applications=[
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/loans/applications/register", None, 1)


def test_loans_register_applications_throws_client_request_error() -> None:
    """Test registerApplications endpoint error response (ClientRequestError) with WireMock"""
    test_id = "loans.register_applications.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register_applications(
            applications=[
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/loans/applications/register", None, 1)


def test_loans_register_applications_throws_server_error() -> None:
    """Test registerApplications endpoint error response (ServerError) with WireMock"""
    test_id = "loans.register_applications.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register_applications(
            applications=[
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
                {
                    "user_token": "user_token",
                    "application_id": "application_id",
                    "type": "PERSONAL",
                    "decision": "APPROVED",
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/loans/applications/register", None, 1)


def test_loans_register() -> None:
    """Test register endpoint with WireMock"""
    test_id = "loans.register.0"
    client = get_client(test_id)
    client.loans.register(
        loans=[
            {
                "user_token": "user_token",
                "loan_id": "loan_id",
                "type": "PERSONAL",
                "payment_schedule": "DAILY",
                "opened_date": datetime.date.fromisoformat("2023-01-15"),
                "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
            }
        ],
    )
    verify_request_count(test_id, "POST", "/cra/loans/register", None, 1)


def test_loans_register_throws_bad_request_error() -> None:
    """Test register endpoint error response (BadRequestError) with WireMock"""
    test_id = "loans.register.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register(
            loans=[
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/loans/register", None, 1)


def test_loans_register_throws_unauthorized_error() -> None:
    """Test register endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "loans.register.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register(
            loans=[
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/loans/register", None, 1)


def test_loans_register_throws_too_many_requests_error() -> None:
    """Test register endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "loans.register.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register(
            loans=[
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/loans/register", None, 1)


def test_loans_register_throws_internal_server_error() -> None:
    """Test register endpoint error response (InternalServerError) with WireMock"""
    test_id = "loans.register.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register(
            loans=[
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/loans/register", None, 1)


def test_loans_register_throws_client_request_error() -> None:
    """Test register endpoint error response (ClientRequestError) with WireMock"""
    test_id = "loans.register.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register(
            loans=[
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/loans/register", None, 1)


def test_loans_register_throws_server_error() -> None:
    """Test register endpoint error response (ServerError) with WireMock"""
    test_id = "loans.register.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.register(
            loans=[
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "user_token": "user_token",
                    "loan_id": "loan_id",
                    "type": "PERSONAL",
                    "payment_schedule": "DAILY",
                    "opened_date": datetime.date.fromisoformat("2023-01-15"),
                    "opened_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/loans/register", None, 1)


def test_loans_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "loans.update.0"
    client = get_client(test_id)
    client.loans.update(
        loans=[{}],
    )
    verify_request_count(test_id, "POST", "/cra/loans/update", None, 1)


def test_loans_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "loans.update.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.update(
            loans=[{}, {}],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/loans/update", None, 1)


def test_loans_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "loans.update.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.update(
            loans=[{}, {}],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/loans/update", None, 1)


def test_loans_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "loans.update.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.update(
            loans=[{}, {}],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/loans/update", None, 1)


def test_loans_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "loans.update.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.update(
            loans=[{}, {}],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/loans/update", None, 1)


def test_loans_update_throws_client_request_error() -> None:
    """Test update endpoint error response (ClientRequestError) with WireMock"""
    test_id = "loans.update.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.update(
            loans=[{}, {}],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/loans/update", None, 1)


def test_loans_update_throws_server_error() -> None:
    """Test update endpoint error response (ServerError) with WireMock"""
    test_id = "loans.update.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.update(
            loans=[{}, {}],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/loans/update", None, 1)


def test_loans_unregister() -> None:
    """Test unregister endpoint with WireMock"""
    test_id = "loans.unregister.0"
    client = get_client(test_id)
    client.loans.unregister(
        loans=[
            {
                "loan_id": "loan_id",
                "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
            }
        ],
    )
    verify_request_count(test_id, "POST", "/cra/loans/unregister", None, 1)


def test_loans_unregister_throws_bad_request_error() -> None:
    """Test unregister endpoint error response (BadRequestError) with WireMock"""
    test_id = "loans.unregister.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.unregister(
            loans=[
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/loans/unregister", None, 1)


def test_loans_unregister_throws_unauthorized_error() -> None:
    """Test unregister endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "loans.unregister.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.unregister(
            loans=[
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/loans/unregister", None, 1)


def test_loans_unregister_throws_too_many_requests_error() -> None:
    """Test unregister endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "loans.unregister.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.unregister(
            loans=[
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/loans/unregister", None, 1)


def test_loans_unregister_throws_internal_server_error() -> None:
    """Test unregister endpoint error response (InternalServerError) with WireMock"""
    test_id = "loans.unregister.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.unregister(
            loans=[
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/loans/unregister", None, 1)


def test_loans_unregister_throws_client_request_error() -> None:
    """Test unregister endpoint error response (ClientRequestError) with WireMock"""
    test_id = "loans.unregister.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.unregister(
            loans=[
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/loans/unregister", None, 1)


def test_loans_unregister_throws_server_error() -> None:
    """Test unregister endpoint error response (ServerError) with WireMock"""
    test_id = "loans.unregister.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.loans.unregister(
            loans=[
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
                {
                    "loan_id": "loan_id",
                    "closed_with_status": {"status": "APPROVED", "date": datetime.date.fromisoformat("2023-01-15")},
                },
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/loans/unregister", None, 1)
