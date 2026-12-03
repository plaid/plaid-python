import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_fdx_notifications() -> None:
    """Test notifications endpoint with WireMock"""
    test_id = "fdx.notifications.0"
    client = get_client(test_id)
    client.fdx.notifications(
        notification_id="notificationId",
        type="ACCOUNT_TAKEOVER",
        sent_on=datetime.datetime.fromisoformat("2021-07-15T14:46:41+00:00"),
        category="SECURITY",
        notification_payload={},
    )
    verify_request_count(test_id, "POST", "/fdx/notifications", None, 1)


def test_fdx_notifications_throws_bad_request_error() -> None:
    """Test notifications endpoint error response (BadRequestError) with WireMock"""
    test_id = "fdx.notifications.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.notifications(
            notification_id="notificationId",
            type="ACCOUNT_TAKEOVER",
            sent_on=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            category="SECURITY",
            notification_payload={},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/fdx/notifications", None, 1)


def test_fdx_notifications_throws_unauthorized_error() -> None:
    """Test notifications endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "fdx.notifications.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.notifications(
            notification_id="notificationId",
            type="ACCOUNT_TAKEOVER",
            sent_on=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            category="SECURITY",
            notification_payload={},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/fdx/notifications", None, 1)


def test_fdx_notifications_throws_too_many_requests_error() -> None:
    """Test notifications endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "fdx.notifications.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.notifications(
            notification_id="notificationId",
            type="ACCOUNT_TAKEOVER",
            sent_on=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            category="SECURITY",
            notification_payload={},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/fdx/notifications", None, 1)


def test_fdx_notifications_throws_internal_server_error() -> None:
    """Test notifications endpoint error response (InternalServerError) with WireMock"""
    test_id = "fdx.notifications.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.notifications(
            notification_id="notificationId",
            type="ACCOUNT_TAKEOVER",
            sent_on=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            category="SECURITY",
            notification_payload={},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/fdx/notifications", None, 1)


def test_fdx_notifications_throws_client_request_error() -> None:
    """Test notifications endpoint error response (ClientRequestError) with WireMock"""
    test_id = "fdx.notifications.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.notifications(
            notification_id="notificationId",
            type="ACCOUNT_TAKEOVER",
            sent_on=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            category="SECURITY",
            notification_payload={},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/fdx/notifications", None, 1)


def test_fdx_notifications_throws_server_error() -> None:
    """Test notifications endpoint error response (ServerError) with WireMock"""
    test_id = "fdx.notifications.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.notifications(
            notification_id="notificationId",
            type="ACCOUNT_TAKEOVER",
            sent_on=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            category="SECURITY",
            notification_payload={},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/fdx/notifications", None, 1)


def test_fdx_get_recipients() -> None:
    """Test getRecipients endpoint with WireMock"""
    test_id = "fdx.get_recipients.0"
    client = get_client(test_id)
    client.fdx.get_recipients()
    verify_request_count(test_id, "GET", "/fdx/recipients", None, 1)


def test_fdx_get_recipients_throws_bad_request_error() -> None:
    """Test getRecipients endpoint error response (BadRequestError) with WireMock"""
    test_id = "fdx.get_recipients.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipients()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/recipients", None, 1)


def test_fdx_get_recipients_throws_unauthorized_error() -> None:
    """Test getRecipients endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "fdx.get_recipients.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipients()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "GET", "/fdx/recipients", None, 1)


def test_fdx_get_recipients_throws_too_many_requests_error() -> None:
    """Test getRecipients endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "fdx.get_recipients.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipients()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "GET", "/fdx/recipients", None, 1)


def test_fdx_get_recipients_throws_internal_server_error() -> None:
    """Test getRecipients endpoint error response (InternalServerError) with WireMock"""
    test_id = "fdx.get_recipients.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipients()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/recipients", None, 1)


def test_fdx_get_recipients_throws_client_request_error() -> None:
    """Test getRecipients endpoint error response (ClientRequestError) with WireMock"""
    test_id = "fdx.get_recipients.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipients()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/recipients", None, 1)


def test_fdx_get_recipients_throws_server_error() -> None:
    """Test getRecipients endpoint error response (ServerError) with WireMock"""
    test_id = "fdx.get_recipients.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipients()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/recipients", None, 1)


def test_fdx_get_consents() -> None:
    """Test getConsents endpoint with WireMock"""
    test_id = "fdx.get_consents.0"
    client = get_client(test_id)
    client.fdx.get_consents(
        customer_id="customerId",
    )
    verify_request_count(test_id, "GET", "/fdx/consents", {"customerId": "customerId"}, 1)


def test_fdx_get_consents_throws_bad_request_error() -> None:
    """Test getConsents endpoint error response (BadRequestError) with WireMock"""
    test_id = "fdx.get_consents.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consents(
            customer_id="customerId",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/consents", {"customerId": "customerId"}, 1)


def test_fdx_get_consents_throws_unauthorized_error() -> None:
    """Test getConsents endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "fdx.get_consents.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consents(
            customer_id="customerId",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "GET", "/fdx/consents", {"customerId": "customerId"}, 1)


def test_fdx_get_consents_throws_too_many_requests_error() -> None:
    """Test getConsents endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "fdx.get_consents.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consents(
            customer_id="customerId",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "GET", "/fdx/consents", {"customerId": "customerId"}, 1)


def test_fdx_get_consents_throws_internal_server_error() -> None:
    """Test getConsents endpoint error response (InternalServerError) with WireMock"""
    test_id = "fdx.get_consents.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consents(
            customer_id="customerId",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/consents", {"customerId": "customerId"}, 1)


def test_fdx_get_consents_throws_client_request_error() -> None:
    """Test getConsents endpoint error response (ClientRequestError) with WireMock"""
    test_id = "fdx.get_consents.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consents(
            customer_id="customerId",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/consents", {"customerId": "customerId"}, 1)


def test_fdx_get_consents_throws_server_error() -> None:
    """Test getConsents endpoint error response (ServerError) with WireMock"""
    test_id = "fdx.get_consents.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consents(
            customer_id="customerId",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/consents", {"customerId": "customerId"}, 1)


def test_fdx_get_consent_revocation() -> None:
    """Test getConsentRevocation endpoint with WireMock"""
    test_id = "fdx.get_consent_revocation.0"
    client = get_client(test_id)
    client.fdx.get_consent_revocation(
        consent_id="consentId",
    )
    verify_request_count(test_id, "GET", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_get_consent_revocation_throws_bad_request_error() -> None:
    """Test getConsentRevocation endpoint error response (BadRequestError) with WireMock"""
    test_id = "fdx.get_consent_revocation.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent_revocation(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_get_consent_revocation_throws_unauthorized_error() -> None:
    """Test getConsentRevocation endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "fdx.get_consent_revocation.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent_revocation(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "GET", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_get_consent_revocation_throws_too_many_requests_error() -> None:
    """Test getConsentRevocation endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "fdx.get_consent_revocation.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent_revocation(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "GET", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_get_consent_revocation_throws_internal_server_error() -> None:
    """Test getConsentRevocation endpoint error response (InternalServerError) with WireMock"""
    test_id = "fdx.get_consent_revocation.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent_revocation(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_get_consent_revocation_throws_client_request_error() -> None:
    """Test getConsentRevocation endpoint error response (ClientRequestError) with WireMock"""
    test_id = "fdx.get_consent_revocation.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent_revocation(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_get_consent_revocation_throws_server_error() -> None:
    """Test getConsentRevocation endpoint error response (ServerError) with WireMock"""
    test_id = "fdx.get_consent_revocation.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent_revocation(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_revoke_consent() -> None:
    """Test revokeConsent endpoint with WireMock"""
    test_id = "fdx.revoke_consent.0"
    client = get_client(test_id)
    client.fdx.revoke_consent(
        consent_id="consentId",
        initiator="DATA_ACCESS_PLATFORM",
        reason="BUSINESS_RULE",
    )
    verify_request_count(test_id, "PUT", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_revoke_consent_throws_bad_request_error() -> None:
    """Test revokeConsent endpoint error response (BadRequestError) with WireMock"""
    test_id = "fdx.revoke_consent.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.revoke_consent(
            consent_id="consentId",
            initiator="DATA_ACCESS_PLATFORM",
            reason="BUSINESS_RULE",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "PUT", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_revoke_consent_throws_unauthorized_error() -> None:
    """Test revokeConsent endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "fdx.revoke_consent.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.revoke_consent(
            consent_id="consentId",
            initiator="DATA_ACCESS_PLATFORM",
            reason="BUSINESS_RULE",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "PUT", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_revoke_consent_throws_too_many_requests_error() -> None:
    """Test revokeConsent endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "fdx.revoke_consent.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.revoke_consent(
            consent_id="consentId",
            initiator="DATA_ACCESS_PLATFORM",
            reason="BUSINESS_RULE",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "PUT", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_revoke_consent_throws_internal_server_error() -> None:
    """Test revokeConsent endpoint error response (InternalServerError) with WireMock"""
    test_id = "fdx.revoke_consent.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.revoke_consent(
            consent_id="consentId",
            initiator="DATA_ACCESS_PLATFORM",
            reason="BUSINESS_RULE",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "PUT", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_revoke_consent_throws_client_request_error() -> None:
    """Test revokeConsent endpoint error response (ClientRequestError) with WireMock"""
    test_id = "fdx.revoke_consent.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.revoke_consent(
            consent_id="consentId",
            initiator="DATA_ACCESS_PLATFORM",
            reason="BUSINESS_RULE",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "PUT", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_revoke_consent_throws_server_error() -> None:
    """Test revokeConsent endpoint error response (ServerError) with WireMock"""
    test_id = "fdx.revoke_consent.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.revoke_consent(
            consent_id="consentId",
            initiator="DATA_ACCESS_PLATFORM",
            reason="BUSINESS_RULE",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "PUT", "/fdx/consents/consentId/revocation", None, 1)


def test_fdx_get_consent() -> None:
    """Test getConsent endpoint with WireMock"""
    test_id = "fdx.get_consent.0"
    client = get_client(test_id)
    client.fdx.get_consent(
        consent_id="consentId",
    )
    verify_request_count(test_id, "GET", "/fdx/consents/consentId", None, 1)


def test_fdx_get_consent_throws_bad_request_error() -> None:
    """Test getConsent endpoint error response (BadRequestError) with WireMock"""
    test_id = "fdx.get_consent.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/consents/consentId", None, 1)


def test_fdx_get_consent_throws_unauthorized_error() -> None:
    """Test getConsent endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "fdx.get_consent.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "GET", "/fdx/consents/consentId", None, 1)


def test_fdx_get_consent_throws_too_many_requests_error() -> None:
    """Test getConsent endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "fdx.get_consent.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "GET", "/fdx/consents/consentId", None, 1)


def test_fdx_get_consent_throws_internal_server_error() -> None:
    """Test getConsent endpoint error response (InternalServerError) with WireMock"""
    test_id = "fdx.get_consent.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/consents/consentId", None, 1)


def test_fdx_get_consent_throws_client_request_error() -> None:
    """Test getConsent endpoint error response (ClientRequestError) with WireMock"""
    test_id = "fdx.get_consent.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/consents/consentId", None, 1)


def test_fdx_get_consent_throws_server_error() -> None:
    """Test getConsent endpoint error response (ServerError) with WireMock"""
    test_id = "fdx.get_consent.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_consent(
            consent_id="consentId",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/consents/consentId", None, 1)


def test_fdx_get_recipient() -> None:
    """Test getRecipient endpoint with WireMock"""
    test_id = "fdx.get_recipient.0"
    client = get_client(test_id)
    client.fdx.get_recipient(
        recipient_id="recipientId",
    )
    verify_request_count(test_id, "GET", "/fdx/recipient/recipientId", None, 1)


def test_fdx_get_recipient_throws_bad_request_error() -> None:
    """Test getRecipient endpoint error response (BadRequestError) with WireMock"""
    test_id = "fdx.get_recipient.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipient(
            recipient_id="recipientId",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/recipient/recipientId", None, 1)


def test_fdx_get_recipient_throws_unauthorized_error() -> None:
    """Test getRecipient endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "fdx.get_recipient.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipient(
            recipient_id="recipientId",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "GET", "/fdx/recipient/recipientId", None, 1)


def test_fdx_get_recipient_throws_too_many_requests_error() -> None:
    """Test getRecipient endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "fdx.get_recipient.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipient(
            recipient_id="recipientId",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "GET", "/fdx/recipient/recipientId", None, 1)


def test_fdx_get_recipient_throws_internal_server_error() -> None:
    """Test getRecipient endpoint error response (InternalServerError) with WireMock"""
    test_id = "fdx.get_recipient.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipient(
            recipient_id="recipientId",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/recipient/recipientId", None, 1)


def test_fdx_get_recipient_throws_client_request_error() -> None:
    """Test getRecipient endpoint error response (ClientRequestError) with WireMock"""
    test_id = "fdx.get_recipient.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipient(
            recipient_id="recipientId",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "GET", "/fdx/recipient/recipientId", None, 1)


def test_fdx_get_recipient_throws_server_error() -> None:
    """Test getRecipient endpoint error response (ServerError) with WireMock"""
    test_id = "fdx.get_recipient.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.fdx.get_recipient(
            recipient_id="recipientId",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "GET", "/fdx/recipient/recipientId", None, 1)
