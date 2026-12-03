import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_partner_create_customer() -> None:
    """Test createCustomer endpoint with WireMock"""
    test_id = "partner.create_customer.0"
    client = get_client(test_id)
    client.partner.create_customer(
        company_name="Plaid",
        is_diligence_attested=True,
        products=["auth", "identity"],
        create_link_customization=True,
        legal_entity_name="Plaid",
        website="plaid.com",
        application_name="Plaid",
        technical_contact={"given_name": "Alice", "family_name": "Smith", "email": "alice.smith@example.com"},
        billing_contact={"given_name": "Bob", "family_name": "Jones", "email": "bob.jones@example.com"},
        customer_support_info={
            "email": "support@example.com",
            "phone_number": "1234567890",
            "contact_url": "example.com/contact",
            "link_update_url": "example.com/update",
        },
        address={
            "city": "New York",
            "street": "123 Main St",
            "region": "NY",
            "postal_code": "12345",
            "country_code": "US",
        },
        is_bank_addendum_completed=True,
        redirect_uris=["http://localhost/oauth.html", "https://www.example.com/oauth.html"],
    )
    verify_request_count(test_id, "POST", "/partner/customer/create", None, 1)


def test_partner_create_customer_throws_bad_request_error() -> None:
    """Test createCustomer endpoint error response (BadRequestError) with WireMock"""
    test_id = "partner.create_customer.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer(
            company_name="company_name",
            is_diligence_attested=True,
            legal_entity_name="legal_entity_name",
            website="website",
            application_name="application_name",
            address={},
            is_bank_addendum_completed=True,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/create", None, 1)


def test_partner_create_customer_throws_unauthorized_error() -> None:
    """Test createCustomer endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "partner.create_customer.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer(
            company_name="company_name",
            is_diligence_attested=True,
            legal_entity_name="legal_entity_name",
            website="website",
            application_name="application_name",
            address={},
            is_bank_addendum_completed=True,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/partner/customer/create", None, 1)


def test_partner_create_customer_throws_too_many_requests_error() -> None:
    """Test createCustomer endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "partner.create_customer.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer(
            company_name="company_name",
            is_diligence_attested=True,
            legal_entity_name="legal_entity_name",
            website="website",
            application_name="application_name",
            address={},
            is_bank_addendum_completed=True,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/partner/customer/create", None, 1)


def test_partner_create_customer_throws_internal_server_error() -> None:
    """Test createCustomer endpoint error response (InternalServerError) with WireMock"""
    test_id = "partner.create_customer.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer(
            company_name="company_name",
            is_diligence_attested=True,
            legal_entity_name="legal_entity_name",
            website="website",
            application_name="application_name",
            address={},
            is_bank_addendum_completed=True,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/create", None, 1)


def test_partner_create_customer_throws_client_request_error() -> None:
    """Test createCustomer endpoint error response (ClientRequestError) with WireMock"""
    test_id = "partner.create_customer.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer(
            company_name="company_name",
            is_diligence_attested=True,
            legal_entity_name="legal_entity_name",
            website="website",
            application_name="application_name",
            address={},
            is_bank_addendum_completed=True,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/create", None, 1)


def test_partner_create_customer_throws_server_error() -> None:
    """Test createCustomer endpoint error response (ServerError) with WireMock"""
    test_id = "partner.create_customer.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer(
            company_name="company_name",
            is_diligence_attested=True,
            legal_entity_name="legal_entity_name",
            website="website",
            application_name="application_name",
            address={},
            is_bank_addendum_completed=True,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/create", None, 1)


def test_partner_get_customer() -> None:
    """Test getCustomer endpoint with WireMock"""
    test_id = "partner.get_customer.0"
    client = get_client(test_id)
    client.partner.get_customer(
        end_customer_client_id="7f57eb3d2a9j6480121fx361",
    )
    verify_request_count(test_id, "POST", "/partner/customer/get", None, 1)


def test_partner_get_customer_throws_bad_request_error() -> None:
    """Test getCustomer endpoint error response (BadRequestError) with WireMock"""
    test_id = "partner.get_customer.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/get", None, 1)


def test_partner_get_customer_throws_unauthorized_error() -> None:
    """Test getCustomer endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "partner.get_customer.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/partner/customer/get", None, 1)


def test_partner_get_customer_throws_too_many_requests_error() -> None:
    """Test getCustomer endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "partner.get_customer.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/partner/customer/get", None, 1)


def test_partner_get_customer_throws_internal_server_error() -> None:
    """Test getCustomer endpoint error response (InternalServerError) with WireMock"""
    test_id = "partner.get_customer.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/get", None, 1)


def test_partner_get_customer_throws_client_request_error() -> None:
    """Test getCustomer endpoint error response (ClientRequestError) with WireMock"""
    test_id = "partner.get_customer.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/get", None, 1)


def test_partner_get_customer_throws_server_error() -> None:
    """Test getCustomer endpoint error response (ServerError) with WireMock"""
    test_id = "partner.get_customer.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/get", None, 1)


def test_partner_enable_customer() -> None:
    """Test enableCustomer endpoint with WireMock"""
    test_id = "partner.enable_customer.0"
    client = get_client(test_id)
    client.partner.enable_customer(
        end_customer_client_id="7f57eb3d2a9j6480121fx361",
    )
    verify_request_count(test_id, "POST", "/partner/customer/enable", None, 1)


def test_partner_enable_customer_throws_bad_request_error() -> None:
    """Test enableCustomer endpoint error response (BadRequestError) with WireMock"""
    test_id = "partner.enable_customer.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/enable", None, 1)


def test_partner_enable_customer_throws_unauthorized_error() -> None:
    """Test enableCustomer endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "partner.enable_customer.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/partner/customer/enable", None, 1)


def test_partner_enable_customer_throws_too_many_requests_error() -> None:
    """Test enableCustomer endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "partner.enable_customer.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/partner/customer/enable", None, 1)


def test_partner_enable_customer_throws_internal_server_error() -> None:
    """Test enableCustomer endpoint error response (InternalServerError) with WireMock"""
    test_id = "partner.enable_customer.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/enable", None, 1)


def test_partner_enable_customer_throws_client_request_error() -> None:
    """Test enableCustomer endpoint error response (ClientRequestError) with WireMock"""
    test_id = "partner.enable_customer.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/enable", None, 1)


def test_partner_enable_customer_throws_server_error() -> None:
    """Test enableCustomer endpoint error response (ServerError) with WireMock"""
    test_id = "partner.enable_customer.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/enable", None, 1)


def test_partner_remove_customer() -> None:
    """Test removeCustomer endpoint with WireMock"""
    test_id = "partner.remove_customer.0"
    client = get_client(test_id)
    client.partner.remove_customer(
        end_customer_client_id="7f57eb3d2a9j6480121fx361",
    )
    verify_request_count(test_id, "POST", "/partner/customer/remove", None, 1)


def test_partner_remove_customer_throws_bad_request_error() -> None:
    """Test removeCustomer endpoint error response (BadRequestError) with WireMock"""
    test_id = "partner.remove_customer.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.remove_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/remove", None, 1)


def test_partner_remove_customer_throws_unauthorized_error() -> None:
    """Test removeCustomer endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "partner.remove_customer.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.remove_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/partner/customer/remove", None, 1)


def test_partner_remove_customer_throws_too_many_requests_error() -> None:
    """Test removeCustomer endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "partner.remove_customer.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.remove_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/partner/customer/remove", None, 1)


def test_partner_remove_customer_throws_internal_server_error() -> None:
    """Test removeCustomer endpoint error response (InternalServerError) with WireMock"""
    test_id = "partner.remove_customer.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.remove_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/remove", None, 1)


def test_partner_remove_customer_throws_client_request_error() -> None:
    """Test removeCustomer endpoint error response (ClientRequestError) with WireMock"""
    test_id = "partner.remove_customer.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.remove_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/remove", None, 1)


def test_partner_remove_customer_throws_server_error() -> None:
    """Test removeCustomer endpoint error response (ServerError) with WireMock"""
    test_id = "partner.remove_customer.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.remove_customer(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/remove", None, 1)


def test_partner_get_customer_oauth_institutions() -> None:
    """Test getCustomerOauthInstitutions endpoint with WireMock"""
    test_id = "partner.get_customer_oauth_institutions.0"
    client = get_client(test_id)
    client.partner.get_customer_oauth_institutions(
        end_customer_client_id="7f57eb3d2a9j6480121fx361",
    )
    verify_request_count(test_id, "POST", "/partner/customer/oauth_institutions/get", None, 1)


def test_partner_get_customer_oauth_institutions_throws_bad_request_error() -> None:
    """Test getCustomerOauthInstitutions endpoint error response (BadRequestError) with WireMock"""
    test_id = "partner.get_customer_oauth_institutions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_oauth_institutions(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/oauth_institutions/get", None, 1)


def test_partner_get_customer_oauth_institutions_throws_unauthorized_error() -> None:
    """Test getCustomerOauthInstitutions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "partner.get_customer_oauth_institutions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_oauth_institutions(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/partner/customer/oauth_institutions/get", None, 1)


def test_partner_get_customer_oauth_institutions_throws_too_many_requests_error() -> None:
    """Test getCustomerOauthInstitutions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "partner.get_customer_oauth_institutions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_oauth_institutions(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/partner/customer/oauth_institutions/get", None, 1)


def test_partner_get_customer_oauth_institutions_throws_internal_server_error() -> None:
    """Test getCustomerOauthInstitutions endpoint error response (InternalServerError) with WireMock"""
    test_id = "partner.get_customer_oauth_institutions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_oauth_institutions(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/oauth_institutions/get", None, 1)


def test_partner_get_customer_oauth_institutions_throws_client_request_error() -> None:
    """Test getCustomerOauthInstitutions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "partner.get_customer_oauth_institutions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_oauth_institutions(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/partner/customer/oauth_institutions/get", None, 1)


def test_partner_get_customer_oauth_institutions_throws_server_error() -> None:
    """Test getCustomerOauthInstitutions endpoint error response (ServerError) with WireMock"""
    test_id = "partner.get_customer_oauth_institutions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_oauth_institutions(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/partner/customer/oauth_institutions/get", None, 1)


def test_partner_create_customer_v1() -> None:
    """Test createCustomerV1 endpoint with WireMock"""
    test_id = "partner.create_customer_v1.0"
    client = get_client(test_id)
    client.partner.create_customer_v1(
        company_name="Plaid",
        products=["auth", "identity"],
        create_link_customization=True,
        legal_entity_name="Plaid",
        website="plaid.com",
        application_name="Plaid",
        technical_contact={"given_name": "Alice", "family_name": "Smith", "email": "alice.smith@example.com"},
        billing_contact={"given_name": "Bob", "family_name": "Jones", "email": "bob.jones@example.com"},
        customer_support_info={
            "email": "support@example.com",
            "phone_number": "1234567890",
            "contact_url": "example.com/contact",
            "link_update_url": "example.com/update",
        },
        address={
            "city": "New York",
            "street": "123 Main St",
            "region": "NY",
            "postal_code": "12345",
            "country_code": "US",
        },
        redirect_uris=["http://localhost/oauth.html", "https://www.example.com/oauth.html"],
    )
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/create", None, 1)


def test_partner_create_customer_v1_throws_bad_request_error() -> None:
    """Test createCustomerV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "partner.create_customer_v1.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer_v1(
            company_name="company_name",
            website="website",
            application_name="application_name",
            customer_support_info={},
            address={},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/create", None, 1)


def test_partner_create_customer_v1_throws_unauthorized_error() -> None:
    """Test createCustomerV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "partner.create_customer_v1.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer_v1(
            company_name="company_name",
            website="website",
            application_name="application_name",
            customer_support_info={},
            address={},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/create", None, 1)


def test_partner_create_customer_v1_throws_too_many_requests_error() -> None:
    """Test createCustomerV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "partner.create_customer_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer_v1(
            company_name="company_name",
            website="website",
            application_name="application_name",
            customer_support_info={},
            address={},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/create", None, 1)


def test_partner_create_customer_v1_throws_internal_server_error() -> None:
    """Test createCustomerV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "partner.create_customer_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer_v1(
            company_name="company_name",
            website="website",
            application_name="application_name",
            customer_support_info={},
            address={},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/create", None, 1)


def test_partner_create_customer_v1_throws_client_request_error() -> None:
    """Test createCustomerV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "partner.create_customer_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer_v1(
            company_name="company_name",
            website="website",
            application_name="application_name",
            customer_support_info={},
            address={},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/create", None, 1)


def test_partner_create_customer_v1_throws_server_error() -> None:
    """Test createCustomerV1 endpoint error response (ServerError) with WireMock"""
    test_id = "partner.create_customer_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.create_customer_v1(
            company_name="company_name",
            website="website",
            application_name="application_name",
            customer_support_info={},
            address={},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/create", None, 1)


def test_partner_get_customer_v1() -> None:
    """Test getCustomerV1 endpoint with WireMock"""
    test_id = "partner.get_customer_v1.0"
    client = get_client(test_id)
    client.partner.get_customer_v1(
        end_customer_client_id="634758733ebb4f00134b85ea",
    )
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/get", None, 1)


def test_partner_get_customer_v1_throws_bad_request_error() -> None:
    """Test getCustomerV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "partner.get_customer_v1.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/get", None, 1)


def test_partner_get_customer_v1_throws_unauthorized_error() -> None:
    """Test getCustomerV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "partner.get_customer_v1.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/get", None, 1)


def test_partner_get_customer_v1_throws_too_many_requests_error() -> None:
    """Test getCustomerV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "partner.get_customer_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/get", None, 1)


def test_partner_get_customer_v1_throws_internal_server_error() -> None:
    """Test getCustomerV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "partner.get_customer_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/get", None, 1)


def test_partner_get_customer_v1_throws_client_request_error() -> None:
    """Test getCustomerV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "partner.get_customer_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/get", None, 1)


def test_partner_get_customer_v1_throws_server_error() -> None:
    """Test getCustomerV1 endpoint error response (ServerError) with WireMock"""
    test_id = "partner.get_customer_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.get_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/get", None, 1)


def test_partner_update_customer_v1() -> None:
    """Test updateCustomerV1 endpoint with WireMock"""
    test_id = "partner.update_customer_v1.0"
    client = get_client(test_id)
    client.partner.update_customer_v1(
        end_customer_client_id="634758733ebb4f00134b85ea",
        bank_addendum_acceptance={
            "customer_accepted": True,
            "customer_ip_address": "127.0.0.1",
            "customer_agreement_timestamp": datetime.datetime.fromisoformat("2025-01-01T01:00:00+00:00"),
        },
        questionnaires={
            "cra": {
                "purposes": {"written_instruction": {"use_cases": ["CREDIT_UNDERWRITING", "TENANT_SCREENING"]}},
                "is_third_party_involved": True,
                "is_technical_service_provider_involved": True,
            }
        },
    )
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/update", None, 1)


def test_partner_update_customer_v1_throws_bad_request_error() -> None:
    """Test updateCustomerV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "partner.update_customer_v1.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.update_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/update", None, 1)


def test_partner_update_customer_v1_throws_unauthorized_error() -> None:
    """Test updateCustomerV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "partner.update_customer_v1.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.update_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/update", None, 1)


def test_partner_update_customer_v1_throws_too_many_requests_error() -> None:
    """Test updateCustomerV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "partner.update_customer_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.update_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/update", None, 1)


def test_partner_update_customer_v1_throws_internal_server_error() -> None:
    """Test updateCustomerV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "partner.update_customer_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.update_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/update", None, 1)


def test_partner_update_customer_v1_throws_client_request_error() -> None:
    """Test updateCustomerV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "partner.update_customer_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.update_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/update", None, 1)


def test_partner_update_customer_v1_throws_server_error() -> None:
    """Test updateCustomerV1 endpoint error response (ServerError) with WireMock"""
    test_id = "partner.update_customer_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.update_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/update", None, 1)


def test_partner_enable_customer_v1() -> None:
    """Test enableCustomerV1 endpoint with WireMock"""
    test_id = "partner.enable_customer_v1.0"
    client = get_client(test_id)
    client.partner.enable_customer_v1(
        end_customer_client_id="634758733ebb4f00134b85ea",
        products=["auth"],
    )
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/enable", None, 1)


def test_partner_enable_customer_v1_throws_bad_request_error() -> None:
    """Test enableCustomerV1 endpoint error response (BadRequestError) with WireMock"""
    test_id = "partner.enable_customer_v1.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/enable", None, 1)


def test_partner_enable_customer_v1_throws_unauthorized_error() -> None:
    """Test enableCustomerV1 endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "partner.enable_customer_v1.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/enable", None, 1)


def test_partner_enable_customer_v1_throws_too_many_requests_error() -> None:
    """Test enableCustomerV1 endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "partner.enable_customer_v1.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/enable", None, 1)


def test_partner_enable_customer_v1_throws_internal_server_error() -> None:
    """Test enableCustomerV1 endpoint error response (InternalServerError) with WireMock"""
    test_id = "partner.enable_customer_v1.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/enable", None, 1)


def test_partner_enable_customer_v1_throws_client_request_error() -> None:
    """Test enableCustomerV1 endpoint error response (ClientRequestError) with WireMock"""
    test_id = "partner.enable_customer_v1.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/enable", None, 1)


def test_partner_enable_customer_v1_throws_server_error() -> None:
    """Test enableCustomerV1 endpoint error response (ServerError) with WireMock"""
    test_id = "partner.enable_customer_v1.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.partner.enable_customer_v1(
            end_customer_client_id="end_customer_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/partner/customer/v1/enable", None, 1)
