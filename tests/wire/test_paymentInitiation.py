import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_paymentInitiation_create_recipient() -> None:
    """Test createRecipient endpoint with WireMock"""
    test_id = "payment_initiation.create_recipient.0"
    client = get_client(test_id)
    client.payment_initiation.create_recipient(
        name="name",
    )
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/create", None, 1)


def test_paymentInitiation_create_recipient_throws_bad_request_error() -> None:
    """Test createRecipient endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.create_recipient.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_recipient(
            name="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/create", None, 1)


def test_paymentInitiation_create_recipient_throws_unauthorized_error() -> None:
    """Test createRecipient endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.create_recipient.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_recipient(
            name="x",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/create", None, 1)


def test_paymentInitiation_create_recipient_throws_too_many_requests_error() -> None:
    """Test createRecipient endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.create_recipient.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_recipient(
            name="x",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/create", None, 1)


def test_paymentInitiation_create_recipient_throws_internal_server_error() -> None:
    """Test createRecipient endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.create_recipient.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_recipient(
            name="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/create", None, 1)


def test_paymentInitiation_create_recipient_throws_client_request_error() -> None:
    """Test createRecipient endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.create_recipient.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_recipient(
            name="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/create", None, 1)


def test_paymentInitiation_create_recipient_throws_server_error() -> None:
    """Test createRecipient endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.create_recipient.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_recipient(
            name="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/create", None, 1)


def test_paymentInitiation_reverse_payment() -> None:
    """Test reversePayment endpoint with WireMock"""
    test_id = "payment_initiation.reverse_payment.0"
    client = get_client(test_id)
    client.payment_initiation.reverse_payment(
        payment_id="payment_id",
        idempotency_key="idempotency_key",
        reference="reference",
    )
    verify_request_count(test_id, "POST", "/payment_initiation/payment/reverse", None, 1)


def test_paymentInitiation_reverse_payment_throws_bad_request_error() -> None:
    """Test reversePayment endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.reverse_payment.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.reverse_payment(
            payment_id="payment_id",
            idempotency_key="x",
            reference="banana",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/reverse", None, 1)


def test_paymentInitiation_reverse_payment_throws_unauthorized_error() -> None:
    """Test reversePayment endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.reverse_payment.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.reverse_payment(
            payment_id="payment_id",
            idempotency_key="x",
            reference="banana",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/payment/reverse", None, 1)


def test_paymentInitiation_reverse_payment_throws_too_many_requests_error() -> None:
    """Test reversePayment endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.reverse_payment.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.reverse_payment(
            payment_id="payment_id",
            idempotency_key="x",
            reference="banana",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/payment/reverse", None, 1)


def test_paymentInitiation_reverse_payment_throws_internal_server_error() -> None:
    """Test reversePayment endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.reverse_payment.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.reverse_payment(
            payment_id="payment_id",
            idempotency_key="x",
            reference="banana",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/reverse", None, 1)


def test_paymentInitiation_reverse_payment_throws_client_request_error() -> None:
    """Test reversePayment endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.reverse_payment.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.reverse_payment(
            payment_id="payment_id",
            idempotency_key="x",
            reference="banana",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/reverse", None, 1)


def test_paymentInitiation_reverse_payment_throws_server_error() -> None:
    """Test reversePayment endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.reverse_payment.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.reverse_payment(
            payment_id="payment_id",
            idempotency_key="x",
            reference="banana",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/reverse", None, 1)


def test_paymentInitiation_get_recipient() -> None:
    """Test getRecipient endpoint with WireMock"""
    test_id = "payment_initiation.get_recipient.0"
    client = get_client(test_id)
    client.payment_initiation.get_recipient(
        recipient_id="recipient_id",
    )
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/get", None, 1)


def test_paymentInitiation_get_recipient_throws_bad_request_error() -> None:
    """Test getRecipient endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.get_recipient.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_recipient(
            recipient_id="recipient_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/get", None, 1)


def test_paymentInitiation_get_recipient_throws_unauthorized_error() -> None:
    """Test getRecipient endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.get_recipient.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_recipient(
            recipient_id="recipient_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/get", None, 1)


def test_paymentInitiation_get_recipient_throws_too_many_requests_error() -> None:
    """Test getRecipient endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.get_recipient.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_recipient(
            recipient_id="recipient_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/get", None, 1)


def test_paymentInitiation_get_recipient_throws_internal_server_error() -> None:
    """Test getRecipient endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.get_recipient.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_recipient(
            recipient_id="recipient_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/get", None, 1)


def test_paymentInitiation_get_recipient_throws_client_request_error() -> None:
    """Test getRecipient endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.get_recipient.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_recipient(
            recipient_id="recipient_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/get", None, 1)


def test_paymentInitiation_get_recipient_throws_server_error() -> None:
    """Test getRecipient endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.get_recipient.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_recipient(
            recipient_id="recipient_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/get", None, 1)


def test_paymentInitiation_list_recipients() -> None:
    """Test listRecipients endpoint with WireMock"""
    test_id = "payment_initiation.list_recipients.0"
    client = get_client(test_id)
    client.payment_initiation.list_recipients()
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/list", None, 1)


def test_paymentInitiation_list_recipients_throws_bad_request_error() -> None:
    """Test listRecipients endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.list_recipients.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_recipients()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/list", None, 1)


def test_paymentInitiation_list_recipients_throws_unauthorized_error() -> None:
    """Test listRecipients endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.list_recipients.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_recipients()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/list", None, 1)


def test_paymentInitiation_list_recipients_throws_too_many_requests_error() -> None:
    """Test listRecipients endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.list_recipients.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_recipients()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/list", None, 1)


def test_paymentInitiation_list_recipients_throws_internal_server_error() -> None:
    """Test listRecipients endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.list_recipients.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_recipients()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/list", None, 1)


def test_paymentInitiation_list_recipients_throws_client_request_error() -> None:
    """Test listRecipients endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.list_recipients.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_recipients()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/list", None, 1)


def test_paymentInitiation_list_recipients_throws_server_error() -> None:
    """Test listRecipients endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.list_recipients.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_recipients()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/recipient/list", None, 1)


def test_paymentInitiation_create_payment() -> None:
    """Test createPayment endpoint with WireMock"""
    test_id = "payment_initiation.create_payment.0"
    client = get_client(test_id)
    client.payment_initiation.create_payment(
        recipient_id="recipient_id",
        reference="reference",
        amount={"currency": "GBP", "value": 1.1},
    )
    verify_request_count(test_id, "POST", "/payment_initiation/payment/create", None, 1)


def test_paymentInitiation_create_payment_throws_bad_request_error() -> None:
    """Test createPayment endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.create_payment.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment(
            recipient_id="recipient_id",
            reference="x",
            amount={"currency": "GBP", "value": 1.1},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/create", None, 1)


def test_paymentInitiation_create_payment_throws_unauthorized_error() -> None:
    """Test createPayment endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.create_payment.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment(
            recipient_id="recipient_id",
            reference="x",
            amount={"currency": "GBP", "value": 1.1},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/payment/create", None, 1)


def test_paymentInitiation_create_payment_throws_too_many_requests_error() -> None:
    """Test createPayment endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.create_payment.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment(
            recipient_id="recipient_id",
            reference="x",
            amount={"currency": "GBP", "value": 1.1},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/payment/create", None, 1)


def test_paymentInitiation_create_payment_throws_internal_server_error() -> None:
    """Test createPayment endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.create_payment.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment(
            recipient_id="recipient_id",
            reference="x",
            amount={"currency": "GBP", "value": 1.1},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/create", None, 1)


def test_paymentInitiation_create_payment_throws_client_request_error() -> None:
    """Test createPayment endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.create_payment.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment(
            recipient_id="recipient_id",
            reference="x",
            amount={"currency": "GBP", "value": 1.1},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/create", None, 1)


def test_paymentInitiation_create_payment_throws_server_error() -> None:
    """Test createPayment endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.create_payment.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment(
            recipient_id="recipient_id",
            reference="x",
            amount={"currency": "GBP", "value": 1.1},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/create", None, 1)


def test_paymentInitiation_create_payment_token() -> None:
    """Test createPaymentToken endpoint with WireMock"""
    test_id = "payment_initiation.create_payment_token.0"
    client = get_client(test_id)
    client.payment_initiation.create_payment_token(
        payment_id="payment_id",
    )
    verify_request_count(test_id, "POST", "/payment_initiation/payment/token/create", None, 1)


def test_paymentInitiation_create_payment_token_throws_bad_request_error() -> None:
    """Test createPaymentToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.create_payment_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment_token(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/token/create", None, 1)


def test_paymentInitiation_create_payment_token_throws_unauthorized_error() -> None:
    """Test createPaymentToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.create_payment_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment_token(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/payment/token/create", None, 1)


def test_paymentInitiation_create_payment_token_throws_too_many_requests_error() -> None:
    """Test createPaymentToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.create_payment_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment_token(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/payment/token/create", None, 1)


def test_paymentInitiation_create_payment_token_throws_internal_server_error() -> None:
    """Test createPaymentToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.create_payment_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment_token(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/token/create", None, 1)


def test_paymentInitiation_create_payment_token_throws_client_request_error() -> None:
    """Test createPaymentToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.create_payment_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment_token(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/token/create", None, 1)


def test_paymentInitiation_create_payment_token_throws_server_error() -> None:
    """Test createPaymentToken endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.create_payment_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_payment_token(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/token/create", None, 1)


def test_paymentInitiation_create_consent() -> None:
    """Test createConsent endpoint with WireMock"""
    test_id = "payment_initiation.create_consent.0"
    client = get_client(test_id)
    client.payment_initiation.create_consent(
        recipient_id="recipient_id",
        reference="reference",
        constraints={
            "max_payment_amount": {"currency": "GBP", "value": 1.1},
            "periodic_amounts": [
                {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"}
            ],
        },
    )
    verify_request_count(test_id, "POST", "/payment_initiation/consent/create", None, 1)


def test_paymentInitiation_create_consent_throws_bad_request_error() -> None:
    """Test createConsent endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.create_consent.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_consent(
            recipient_id="recipient_id",
            reference="x",
            constraints={
                "max_payment_amount": {"currency": "GBP", "value": 1.1},
                "periodic_amounts": [
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                ],
            },
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/consent/create", None, 1)


def test_paymentInitiation_create_consent_throws_unauthorized_error() -> None:
    """Test createConsent endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.create_consent.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_consent(
            recipient_id="recipient_id",
            reference="x",
            constraints={
                "max_payment_amount": {"currency": "GBP", "value": 1.1},
                "periodic_amounts": [
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                ],
            },
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/consent/create", None, 1)


def test_paymentInitiation_create_consent_throws_too_many_requests_error() -> None:
    """Test createConsent endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.create_consent.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_consent(
            recipient_id="recipient_id",
            reference="x",
            constraints={
                "max_payment_amount": {"currency": "GBP", "value": 1.1},
                "periodic_amounts": [
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                ],
            },
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/consent/create", None, 1)


def test_paymentInitiation_create_consent_throws_internal_server_error() -> None:
    """Test createConsent endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.create_consent.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_consent(
            recipient_id="recipient_id",
            reference="x",
            constraints={
                "max_payment_amount": {"currency": "GBP", "value": 1.1},
                "periodic_amounts": [
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                ],
            },
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/consent/create", None, 1)


def test_paymentInitiation_create_consent_throws_client_request_error() -> None:
    """Test createConsent endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.create_consent.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_consent(
            recipient_id="recipient_id",
            reference="x",
            constraints={
                "max_payment_amount": {"currency": "GBP", "value": 1.1},
                "periodic_amounts": [
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                ],
            },
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/consent/create", None, 1)


def test_paymentInitiation_create_consent_throws_server_error() -> None:
    """Test createConsent endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.create_consent.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.create_consent(
            recipient_id="recipient_id",
            reference="x",
            constraints={
                "max_payment_amount": {"currency": "GBP", "value": 1.1},
                "periodic_amounts": [
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                    {"amount": {"currency": "GBP", "value": 1.1}, "interval": "DAY", "alignment": "CALENDAR"},
                ],
            },
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/consent/create", None, 1)


def test_paymentInitiation_get_consent() -> None:
    """Test getConsent endpoint with WireMock"""
    test_id = "payment_initiation.get_consent.0"
    client = get_client(test_id)
    client.payment_initiation.get_consent(
        consent_id="consent_id",
    )
    verify_request_count(test_id, "POST", "/payment_initiation/consent/get", None, 1)


def test_paymentInitiation_get_consent_throws_bad_request_error() -> None:
    """Test getConsent endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.get_consent.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/consent/get", None, 1)


def test_paymentInitiation_get_consent_throws_unauthorized_error() -> None:
    """Test getConsent endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.get_consent.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/consent/get", None, 1)


def test_paymentInitiation_get_consent_throws_too_many_requests_error() -> None:
    """Test getConsent endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.get_consent.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/consent/get", None, 1)


def test_paymentInitiation_get_consent_throws_internal_server_error() -> None:
    """Test getConsent endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.get_consent.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/consent/get", None, 1)


def test_paymentInitiation_get_consent_throws_client_request_error() -> None:
    """Test getConsent endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.get_consent.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/consent/get", None, 1)


def test_paymentInitiation_get_consent_throws_server_error() -> None:
    """Test getConsent endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.get_consent.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/consent/get", None, 1)


def test_paymentInitiation_revoke_consent() -> None:
    """Test revokeConsent endpoint with WireMock"""
    test_id = "payment_initiation.revoke_consent.0"
    client = get_client(test_id)
    client.payment_initiation.revoke_consent(
        consent_id="consent_id",
    )
    verify_request_count(test_id, "POST", "/payment_initiation/consent/revoke", None, 1)


def test_paymentInitiation_revoke_consent_throws_bad_request_error() -> None:
    """Test revokeConsent endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.revoke_consent.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.revoke_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/consent/revoke", None, 1)


def test_paymentInitiation_revoke_consent_throws_unauthorized_error() -> None:
    """Test revokeConsent endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.revoke_consent.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.revoke_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/consent/revoke", None, 1)


def test_paymentInitiation_revoke_consent_throws_too_many_requests_error() -> None:
    """Test revokeConsent endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.revoke_consent.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.revoke_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/consent/revoke", None, 1)


def test_paymentInitiation_revoke_consent_throws_internal_server_error() -> None:
    """Test revokeConsent endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.revoke_consent.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.revoke_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/consent/revoke", None, 1)


def test_paymentInitiation_revoke_consent_throws_client_request_error() -> None:
    """Test revokeConsent endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.revoke_consent.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.revoke_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/consent/revoke", None, 1)


def test_paymentInitiation_revoke_consent_throws_server_error() -> None:
    """Test revokeConsent endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.revoke_consent.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.revoke_consent(
            consent_id="consent_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/consent/revoke", None, 1)


def test_paymentInitiation_execute_consent_payment() -> None:
    """Test executeConsentPayment endpoint with WireMock"""
    test_id = "payment_initiation.execute_consent_payment.0"
    client = get_client(test_id)
    client.payment_initiation.execute_consent_payment(
        consent_id="consent_id",
        amount={"currency": "GBP", "value": 1.1},
        idempotency_key="idempotency_key",
    )
    verify_request_count(test_id, "POST", "/payment_initiation/consent/payment/execute", None, 1)


def test_paymentInitiation_execute_consent_payment_throws_bad_request_error() -> None:
    """Test executeConsentPayment endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.execute_consent_payment.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.execute_consent_payment(
            consent_id="consent_id",
            amount={"currency": "GBP", "value": 1.1},
            idempotency_key="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/consent/payment/execute", None, 1)


def test_paymentInitiation_execute_consent_payment_throws_unauthorized_error() -> None:
    """Test executeConsentPayment endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.execute_consent_payment.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.execute_consent_payment(
            consent_id="consent_id",
            amount={"currency": "GBP", "value": 1.1},
            idempotency_key="x",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/consent/payment/execute", None, 1)


def test_paymentInitiation_execute_consent_payment_throws_too_many_requests_error() -> None:
    """Test executeConsentPayment endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.execute_consent_payment.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.execute_consent_payment(
            consent_id="consent_id",
            amount={"currency": "GBP", "value": 1.1},
            idempotency_key="x",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/consent/payment/execute", None, 1)


def test_paymentInitiation_execute_consent_payment_throws_internal_server_error() -> None:
    """Test executeConsentPayment endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.execute_consent_payment.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.execute_consent_payment(
            consent_id="consent_id",
            amount={"currency": "GBP", "value": 1.1},
            idempotency_key="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/consent/payment/execute", None, 1)


def test_paymentInitiation_execute_consent_payment_throws_client_request_error() -> None:
    """Test executeConsentPayment endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.execute_consent_payment.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.execute_consent_payment(
            consent_id="consent_id",
            amount={"currency": "GBP", "value": 1.1},
            idempotency_key="x",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/consent/payment/execute", None, 1)


def test_paymentInitiation_execute_consent_payment_throws_server_error() -> None:
    """Test executeConsentPayment endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.execute_consent_payment.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.execute_consent_payment(
            consent_id="consent_id",
            amount={"currency": "GBP", "value": 1.1},
            idempotency_key="x",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/consent/payment/execute", None, 1)


def test_paymentInitiation_get_payment() -> None:
    """Test getPayment endpoint with WireMock"""
    test_id = "payment_initiation.get_payment.0"
    client = get_client(test_id)
    client.payment_initiation.get_payment(
        payment_id="payment_id",
    )
    verify_request_count(test_id, "POST", "/payment_initiation/payment/get", None, 1)


def test_paymentInitiation_get_payment_throws_bad_request_error() -> None:
    """Test getPayment endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.get_payment.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_payment(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/get", None, 1)


def test_paymentInitiation_get_payment_throws_unauthorized_error() -> None:
    """Test getPayment endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.get_payment.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_payment(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/payment/get", None, 1)


def test_paymentInitiation_get_payment_throws_too_many_requests_error() -> None:
    """Test getPayment endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.get_payment.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_payment(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/payment/get", None, 1)


def test_paymentInitiation_get_payment_throws_internal_server_error() -> None:
    """Test getPayment endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.get_payment.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_payment(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/get", None, 1)


def test_paymentInitiation_get_payment_throws_client_request_error() -> None:
    """Test getPayment endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.get_payment.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_payment(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/get", None, 1)


def test_paymentInitiation_get_payment_throws_server_error() -> None:
    """Test getPayment endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.get_payment.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.get_payment(
            payment_id="payment_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/get", None, 1)


def test_paymentInitiation_list_payments() -> None:
    """Test listPayments endpoint with WireMock"""
    test_id = "payment_initiation.list_payments.0"
    client = get_client(test_id)
    client.payment_initiation.list_payments()
    verify_request_count(test_id, "POST", "/payment_initiation/payment/list", None, 1)


def test_paymentInitiation_list_payments_throws_bad_request_error() -> None:
    """Test listPayments endpoint error response (BadRequestError) with WireMock"""
    test_id = "payment_initiation.list_payments.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_payments()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/list", None, 1)


def test_paymentInitiation_list_payments_throws_unauthorized_error() -> None:
    """Test listPayments endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "payment_initiation.list_payments.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_payments()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/payment_initiation/payment/list", None, 1)


def test_paymentInitiation_list_payments_throws_too_many_requests_error() -> None:
    """Test listPayments endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "payment_initiation.list_payments.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_payments()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/payment_initiation/payment/list", None, 1)


def test_paymentInitiation_list_payments_throws_internal_server_error() -> None:
    """Test listPayments endpoint error response (InternalServerError) with WireMock"""
    test_id = "payment_initiation.list_payments.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_payments()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/list", None, 1)


def test_paymentInitiation_list_payments_throws_client_request_error() -> None:
    """Test listPayments endpoint error response (ClientRequestError) with WireMock"""
    test_id = "payment_initiation.list_payments.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_payments()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/payment_initiation/payment/list", None, 1)


def test_paymentInitiation_list_payments_throws_server_error() -> None:
    """Test listPayments endpoint error response (ServerError) with WireMock"""
    test_id = "payment_initiation.list_payments.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.payment_initiation.list_payments()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/payment_initiation/payment/list", None, 1)
