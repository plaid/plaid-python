import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_processor_signal_evaluate() -> None:
    """Test evaluate endpoint with WireMock"""
    test_id = "processor.signal.evaluate.0"
    client = get_client(test_id)
    client.processor.signal.evaluate(
        processor_token="processor_token",
        client_transaction_id="client_transaction_id",
        amount=1.1,
    )
    verify_request_count(test_id, "POST", "/processor/signal/evaluate", None, 1)


def test_processor_signal_evaluate_throws_bad_request_error() -> None:
    """Test evaluate endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.signal.evaluate.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.evaluate(
            processor_token="processor_token",
            client_transaction_id="x",
            amount=1.1,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/signal/evaluate", None, 1)


def test_processor_signal_evaluate_throws_unauthorized_error() -> None:
    """Test evaluate endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.signal.evaluate.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.evaluate(
            processor_token="processor_token",
            client_transaction_id="x",
            amount=1.1,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/signal/evaluate", None, 1)


def test_processor_signal_evaluate_throws_too_many_requests_error() -> None:
    """Test evaluate endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.signal.evaluate.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.evaluate(
            processor_token="processor_token",
            client_transaction_id="x",
            amount=1.1,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/signal/evaluate", None, 1)


def test_processor_signal_evaluate_throws_internal_server_error() -> None:
    """Test evaluate endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.signal.evaluate.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.evaluate(
            processor_token="processor_token",
            client_transaction_id="x",
            amount=1.1,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/signal/evaluate", None, 1)


def test_processor_signal_evaluate_throws_client_request_error() -> None:
    """Test evaluate endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.signal.evaluate.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.evaluate(
            processor_token="processor_token",
            client_transaction_id="x",
            amount=1.1,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/signal/evaluate", None, 1)


def test_processor_signal_evaluate_throws_server_error() -> None:
    """Test evaluate endpoint error response (ServerError) with WireMock"""
    test_id = "processor.signal.evaluate.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.evaluate(
            processor_token="processor_token",
            client_transaction_id="x",
            amount=1.1,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/signal/evaluate", None, 1)


def test_processor_signal_report_decision() -> None:
    """Test reportDecision endpoint with WireMock"""
    test_id = "processor.signal.report_decision.0"
    client = get_client(test_id)
    client.processor.signal.report_decision(
        processor_token="processor_token",
        client_transaction_id="client_transaction_id",
        initiated=True,
    )
    verify_request_count(test_id, "POST", "/processor/signal/decision/report", None, 1)


def test_processor_signal_report_decision_throws_bad_request_error() -> None:
    """Test reportDecision endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.signal.report_decision.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_decision(
            processor_token="processor_token",
            client_transaction_id="x",
            initiated=True,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/signal/decision/report", None, 1)


def test_processor_signal_report_decision_throws_unauthorized_error() -> None:
    """Test reportDecision endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.signal.report_decision.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_decision(
            processor_token="processor_token",
            client_transaction_id="x",
            initiated=True,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/signal/decision/report", None, 1)


def test_processor_signal_report_decision_throws_too_many_requests_error() -> None:
    """Test reportDecision endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.signal.report_decision.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_decision(
            processor_token="processor_token",
            client_transaction_id="x",
            initiated=True,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/signal/decision/report", None, 1)


def test_processor_signal_report_decision_throws_internal_server_error() -> None:
    """Test reportDecision endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.signal.report_decision.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_decision(
            processor_token="processor_token",
            client_transaction_id="x",
            initiated=True,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/signal/decision/report", None, 1)


def test_processor_signal_report_decision_throws_client_request_error() -> None:
    """Test reportDecision endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.signal.report_decision.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_decision(
            processor_token="processor_token",
            client_transaction_id="x",
            initiated=True,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/signal/decision/report", None, 1)


def test_processor_signal_report_decision_throws_server_error() -> None:
    """Test reportDecision endpoint error response (ServerError) with WireMock"""
    test_id = "processor.signal.report_decision.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_decision(
            processor_token="processor_token",
            client_transaction_id="x",
            initiated=True,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/signal/decision/report", None, 1)


def test_processor_signal_report_return() -> None:
    """Test reportReturn endpoint with WireMock"""
    test_id = "processor.signal.report_return.0"
    client = get_client(test_id)
    client.processor.signal.report_return(
        processor_token="processor_token",
        client_transaction_id="client_transaction_id",
        return_code="return_code",
    )
    verify_request_count(test_id, "POST", "/processor/signal/return/report", None, 1)


def test_processor_signal_report_return_throws_bad_request_error() -> None:
    """Test reportReturn endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.signal.report_return.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_return(
            processor_token="processor_token",
            client_transaction_id="x",
            return_code="return_code",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/signal/return/report", None, 1)


def test_processor_signal_report_return_throws_unauthorized_error() -> None:
    """Test reportReturn endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.signal.report_return.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_return(
            processor_token="processor_token",
            client_transaction_id="x",
            return_code="return_code",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/signal/return/report", None, 1)


def test_processor_signal_report_return_throws_too_many_requests_error() -> None:
    """Test reportReturn endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.signal.report_return.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_return(
            processor_token="processor_token",
            client_transaction_id="x",
            return_code="return_code",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/signal/return/report", None, 1)


def test_processor_signal_report_return_throws_internal_server_error() -> None:
    """Test reportReturn endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.signal.report_return.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_return(
            processor_token="processor_token",
            client_transaction_id="x",
            return_code="return_code",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/signal/return/report", None, 1)


def test_processor_signal_report_return_throws_client_request_error() -> None:
    """Test reportReturn endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.signal.report_return.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_return(
            processor_token="processor_token",
            client_transaction_id="x",
            return_code="return_code",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/signal/return/report", None, 1)


def test_processor_signal_report_return_throws_server_error() -> None:
    """Test reportReturn endpoint error response (ServerError) with WireMock"""
    test_id = "processor.signal.report_return.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.report_return(
            processor_token="processor_token",
            client_transaction_id="x",
            return_code="return_code",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/signal/return/report", None, 1)


def test_processor_signal_prepare() -> None:
    """Test prepare endpoint with WireMock"""
    test_id = "processor.signal.prepare.0"
    client = get_client(test_id)
    client.processor.signal.prepare(
        processor_token="processor_token",
    )
    verify_request_count(test_id, "POST", "/processor/signal/prepare", None, 1)


def test_processor_signal_prepare_throws_bad_request_error() -> None:
    """Test prepare endpoint error response (BadRequestError) with WireMock"""
    test_id = "processor.signal.prepare.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.prepare(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/signal/prepare", None, 1)


def test_processor_signal_prepare_throws_unauthorized_error() -> None:
    """Test prepare endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "processor.signal.prepare.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.prepare(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/processor/signal/prepare", None, 1)


def test_processor_signal_prepare_throws_too_many_requests_error() -> None:
    """Test prepare endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "processor.signal.prepare.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.prepare(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/processor/signal/prepare", None, 1)


def test_processor_signal_prepare_throws_internal_server_error() -> None:
    """Test prepare endpoint error response (InternalServerError) with WireMock"""
    test_id = "processor.signal.prepare.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.prepare(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/signal/prepare", None, 1)


def test_processor_signal_prepare_throws_client_request_error() -> None:
    """Test prepare endpoint error response (ClientRequestError) with WireMock"""
    test_id = "processor.signal.prepare.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.prepare(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/processor/signal/prepare", None, 1)


def test_processor_signal_prepare_throws_server_error() -> None:
    """Test prepare endpoint error response (ServerError) with WireMock"""
    test_id = "processor.signal.prepare.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.processor.signal.prepare(
            processor_token="processor_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/processor/signal/prepare", None, 1)
