import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_transfer_platform_submit_requirement() -> None:
    """Test submitRequirement endpoint with WireMock"""
    test_id = "transfer.platform.submit_requirement.0"
    client = get_client(test_id)
    client.transfer.platform.submit_requirement(
        originator_client_id="originator_client_id",
        requirement_submissions=[{"requirement_type": "requirement_type", "value": "value"}],
    )
    verify_request_count(test_id, "POST", "/transfer/platform/requirement/submit", None, 1)


def test_transfer_platform_submit_requirement_throws_bad_request_error() -> None:
    """Test submitRequirement endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.platform.submit_requirement.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.submit_requirement(
            originator_client_id="originator_client_id",
            requirement_submissions=[
                {"requirement_type": "requirement_type", "value": "value"},
                {"requirement_type": "requirement_type", "value": "value"},
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/platform/requirement/submit", None, 1)


def test_transfer_platform_submit_requirement_throws_unauthorized_error() -> None:
    """Test submitRequirement endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.platform.submit_requirement.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.submit_requirement(
            originator_client_id="originator_client_id",
            requirement_submissions=[
                {"requirement_type": "requirement_type", "value": "value"},
                {"requirement_type": "requirement_type", "value": "value"},
            ],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/platform/requirement/submit", None, 1)


def test_transfer_platform_submit_requirement_throws_too_many_requests_error() -> None:
    """Test submitRequirement endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.platform.submit_requirement.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.submit_requirement(
            originator_client_id="originator_client_id",
            requirement_submissions=[
                {"requirement_type": "requirement_type", "value": "value"},
                {"requirement_type": "requirement_type", "value": "value"},
            ],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/platform/requirement/submit", None, 1)


def test_transfer_platform_submit_requirement_throws_internal_server_error() -> None:
    """Test submitRequirement endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.platform.submit_requirement.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.submit_requirement(
            originator_client_id="originator_client_id",
            requirement_submissions=[
                {"requirement_type": "requirement_type", "value": "value"},
                {"requirement_type": "requirement_type", "value": "value"},
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/platform/requirement/submit", None, 1)


def test_transfer_platform_submit_requirement_throws_client_request_error() -> None:
    """Test submitRequirement endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.platform.submit_requirement.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.submit_requirement(
            originator_client_id="originator_client_id",
            requirement_submissions=[
                {"requirement_type": "requirement_type", "value": "value"},
                {"requirement_type": "requirement_type", "value": "value"},
            ],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/platform/requirement/submit", None, 1)


def test_transfer_platform_submit_requirement_throws_server_error() -> None:
    """Test submitRequirement endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.platform.submit_requirement.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.submit_requirement(
            originator_client_id="originator_client_id",
            requirement_submissions=[
                {"requirement_type": "requirement_type", "value": "value"},
                {"requirement_type": "requirement_type", "value": "value"},
            ],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/platform/requirement/submit", None, 1)


def test_transfer_platform_create_originator() -> None:
    """Test createOriginator endpoint with WireMock"""
    test_id = "transfer.platform.create_originator.0"
    client = get_client(test_id)
    client.transfer.platform.create_originator(
        originator_client_id="originator_client_id",
        tos_acceptance_metadata={
            "agreement_accepted": True,
            "originator_ip_address": "originator_ip_address",
            "agreement_accepted_at": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        },
        originator_reviewed_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
    )
    verify_request_count(test_id, "POST", "/transfer/platform/originator/create", None, 1)


def test_transfer_platform_create_originator_throws_bad_request_error() -> None:
    """Test createOriginator endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.platform.create_originator.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_originator(
            originator_client_id="originator_client_id",
            tos_acceptance_metadata={
                "agreement_accepted": True,
                "originator_ip_address": "originator_ip_address",
                "agreement_accepted_at": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            },
            originator_reviewed_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/platform/originator/create", None, 1)


def test_transfer_platform_create_originator_throws_unauthorized_error() -> None:
    """Test createOriginator endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.platform.create_originator.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_originator(
            originator_client_id="originator_client_id",
            tos_acceptance_metadata={
                "agreement_accepted": True,
                "originator_ip_address": "originator_ip_address",
                "agreement_accepted_at": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            },
            originator_reviewed_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/platform/originator/create", None, 1)


def test_transfer_platform_create_originator_throws_too_many_requests_error() -> None:
    """Test createOriginator endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.platform.create_originator.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_originator(
            originator_client_id="originator_client_id",
            tos_acceptance_metadata={
                "agreement_accepted": True,
                "originator_ip_address": "originator_ip_address",
                "agreement_accepted_at": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            },
            originator_reviewed_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/platform/originator/create", None, 1)


def test_transfer_platform_create_originator_throws_internal_server_error() -> None:
    """Test createOriginator endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.platform.create_originator.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_originator(
            originator_client_id="originator_client_id",
            tos_acceptance_metadata={
                "agreement_accepted": True,
                "originator_ip_address": "originator_ip_address",
                "agreement_accepted_at": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            },
            originator_reviewed_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/platform/originator/create", None, 1)


def test_transfer_platform_create_originator_throws_client_request_error() -> None:
    """Test createOriginator endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.platform.create_originator.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_originator(
            originator_client_id="originator_client_id",
            tos_acceptance_metadata={
                "agreement_accepted": True,
                "originator_ip_address": "originator_ip_address",
                "agreement_accepted_at": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            },
            originator_reviewed_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/platform/originator/create", None, 1)


def test_transfer_platform_create_originator_throws_server_error() -> None:
    """Test createOriginator endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.platform.create_originator.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_originator(
            originator_client_id="originator_client_id",
            tos_acceptance_metadata={
                "agreement_accepted": True,
                "originator_ip_address": "originator_ip_address",
                "agreement_accepted_at": datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            },
            originator_reviewed_at=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/platform/originator/create", None, 1)


def test_transfer_platform_create_person() -> None:
    """Test createPerson endpoint with WireMock"""
    test_id = "transfer.platform.create_person.0"
    client = get_client(test_id)
    client.transfer.platform.create_person(
        originator_client_id="originator_client_id",
    )
    verify_request_count(test_id, "POST", "/transfer/platform/person/create", None, 1)


def test_transfer_platform_create_person_throws_bad_request_error() -> None:
    """Test createPerson endpoint error response (BadRequestError) with WireMock"""
    test_id = "transfer.platform.create_person.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_person(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/platform/person/create", None, 1)


def test_transfer_platform_create_person_throws_unauthorized_error() -> None:
    """Test createPerson endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "transfer.platform.create_person.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_person(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/transfer/platform/person/create", None, 1)


def test_transfer_platform_create_person_throws_too_many_requests_error() -> None:
    """Test createPerson endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "transfer.platform.create_person.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_person(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/transfer/platform/person/create", None, 1)


def test_transfer_platform_create_person_throws_internal_server_error() -> None:
    """Test createPerson endpoint error response (InternalServerError) with WireMock"""
    test_id = "transfer.platform.create_person.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_person(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/platform/person/create", None, 1)


def test_transfer_platform_create_person_throws_client_request_error() -> None:
    """Test createPerson endpoint error response (ClientRequestError) with WireMock"""
    test_id = "transfer.platform.create_person.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_person(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/transfer/platform/person/create", None, 1)


def test_transfer_platform_create_person_throws_server_error() -> None:
    """Test createPerson endpoint error response (ServerError) with WireMock"""
    test_id = "transfer.platform.create_person.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.transfer.platform.create_person(
            originator_client_id="originator_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/transfer/platform/person/create", None, 1)
