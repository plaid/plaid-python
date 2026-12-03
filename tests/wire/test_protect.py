import datetime

import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_protect_get_user_insights() -> None:
    """Test getUserInsights endpoint with WireMock"""
    test_id = "protect.get_user_insights.0"
    client = get_client(test_id)
    client.protect.get_user_insights()
    verify_request_count(test_id, "POST", "/protect/user/insights/get", None, 1)


def test_protect_get_user_insights_throws_bad_request_error() -> None:
    """Test getUserInsights endpoint error response (BadRequestError) with WireMock"""
    test_id = "protect.get_user_insights.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_user_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/user/insights/get", None, 1)


def test_protect_get_user_insights_throws_unauthorized_error() -> None:
    """Test getUserInsights endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "protect.get_user_insights.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_user_insights()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/protect/user/insights/get", None, 1)


def test_protect_get_user_insights_throws_too_many_requests_error() -> None:
    """Test getUserInsights endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "protect.get_user_insights.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_user_insights()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/protect/user/insights/get", None, 1)


def test_protect_get_user_insights_throws_internal_server_error() -> None:
    """Test getUserInsights endpoint error response (InternalServerError) with WireMock"""
    test_id = "protect.get_user_insights.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_user_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/user/insights/get", None, 1)


def test_protect_get_user_insights_throws_client_request_error() -> None:
    """Test getUserInsights endpoint error response (ClientRequestError) with WireMock"""
    test_id = "protect.get_user_insights.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_user_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/user/insights/get", None, 1)


def test_protect_get_user_insights_throws_server_error() -> None:
    """Test getUserInsights endpoint error response (ServerError) with WireMock"""
    test_id = "protect.get_user_insights.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_user_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/user/insights/get", None, 1)


def test_protect_create_report() -> None:
    """Test createReport endpoint with WireMock"""
    test_id = "protect.create_report.0"
    client = get_client(test_id)
    client.protect.create_report(
        report_confidence="CONFIRMED",
        report_type="USER_ACCOUNT_TAKEOVER",
        report_source="INTERNAL_REVIEW",
    )
    verify_request_count(test_id, "POST", "/protect/report/create", None, 1)


def test_protect_create_report_throws_bad_request_error() -> None:
    """Test createReport endpoint error response (BadRequestError) with WireMock"""
    test_id = "protect.create_report.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_report(
            report_confidence="CONFIRMED",
            report_type="USER_ACCOUNT_TAKEOVER",
            report_source="INTERNAL_REVIEW",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/report/create", None, 1)


def test_protect_create_report_throws_unauthorized_error() -> None:
    """Test createReport endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "protect.create_report.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_report(
            report_confidence="CONFIRMED",
            report_type="USER_ACCOUNT_TAKEOVER",
            report_source="INTERNAL_REVIEW",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/protect/report/create", None, 1)


def test_protect_create_report_throws_too_many_requests_error() -> None:
    """Test createReport endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "protect.create_report.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_report(
            report_confidence="CONFIRMED",
            report_type="USER_ACCOUNT_TAKEOVER",
            report_source="INTERNAL_REVIEW",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/protect/report/create", None, 1)


def test_protect_create_report_throws_internal_server_error() -> None:
    """Test createReport endpoint error response (InternalServerError) with WireMock"""
    test_id = "protect.create_report.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_report(
            report_confidence="CONFIRMED",
            report_type="USER_ACCOUNT_TAKEOVER",
            report_source="INTERNAL_REVIEW",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/report/create", None, 1)


def test_protect_create_report_throws_client_request_error() -> None:
    """Test createReport endpoint error response (ClientRequestError) with WireMock"""
    test_id = "protect.create_report.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_report(
            report_confidence="CONFIRMED",
            report_type="USER_ACCOUNT_TAKEOVER",
            report_source="INTERNAL_REVIEW",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/report/create", None, 1)


def test_protect_create_report_throws_server_error() -> None:
    """Test createReport endpoint error response (ServerError) with WireMock"""
    test_id = "protect.create_report.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_report(
            report_confidence="CONFIRMED",
            report_type="USER_ACCOUNT_TAKEOVER",
            report_source="INTERNAL_REVIEW",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/report/create", None, 1)


def test_protect_create_cash_advance_decision() -> None:
    """Test createCashAdvanceDecision endpoint with WireMock"""
    test_id = "protect.create_cash_advance_decision.0"
    client = get_client(test_id)
    client.protect.create_cash_advance_decision(
        user={},
        decision_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
        decision="APPROVED",
    )
    verify_request_count(test_id, "POST", "/protect/cash_advance/decision/create", None, 1)


def test_protect_create_cash_advance_decision_throws_bad_request_error() -> None:
    """Test createCashAdvanceDecision endpoint error response (BadRequestError) with WireMock"""
    test_id = "protect.create_cash_advance_decision.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_decision(
            user={},
            decision_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            decision="APPROVED",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/cash_advance/decision/create", None, 1)


def test_protect_create_cash_advance_decision_throws_unauthorized_error() -> None:
    """Test createCashAdvanceDecision endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "protect.create_cash_advance_decision.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_decision(
            user={},
            decision_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            decision="APPROVED",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/protect/cash_advance/decision/create", None, 1)


def test_protect_create_cash_advance_decision_throws_too_many_requests_error() -> None:
    """Test createCashAdvanceDecision endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "protect.create_cash_advance_decision.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_decision(
            user={},
            decision_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            decision="APPROVED",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/protect/cash_advance/decision/create", None, 1)


def test_protect_create_cash_advance_decision_throws_internal_server_error() -> None:
    """Test createCashAdvanceDecision endpoint error response (InternalServerError) with WireMock"""
    test_id = "protect.create_cash_advance_decision.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_decision(
            user={},
            decision_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            decision="APPROVED",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/cash_advance/decision/create", None, 1)


def test_protect_create_cash_advance_decision_throws_client_request_error() -> None:
    """Test createCashAdvanceDecision endpoint error response (ClientRequestError) with WireMock"""
    test_id = "protect.create_cash_advance_decision.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_decision(
            user={},
            decision_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            decision="APPROVED",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/cash_advance/decision/create", None, 1)


def test_protect_create_cash_advance_decision_throws_server_error() -> None:
    """Test createCashAdvanceDecision endpoint error response (ServerError) with WireMock"""
    test_id = "protect.create_cash_advance_decision.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_decision(
            user={},
            decision_time=datetime.datetime.fromisoformat("2024-01-15T09:30:00+00:00"),
            decision="APPROVED",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/cash_advance/decision/create", None, 1)


def test_protect_create_cash_advance_repayment() -> None:
    """Test createCashAdvanceRepayment endpoint with WireMock"""
    test_id = "protect.create_cash_advance_repayment.0"
    client = get_client(test_id)
    client.protect.create_cash_advance_repayment(
        user={},
        client_advance_id="client_advance_id",
        status="REPAID",
        repayment={"amount_due": {"value": 1.1}, "due_date": datetime.date.fromisoformat("2023-01-15")},
    )
    verify_request_count(test_id, "POST", "/protect/cash_advance/repayment/create", None, 1)


def test_protect_create_cash_advance_repayment_throws_bad_request_error() -> None:
    """Test createCashAdvanceRepayment endpoint error response (BadRequestError) with WireMock"""
    test_id = "protect.create_cash_advance_repayment.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_repayment(
            user={},
            client_advance_id="client_advance_id",
            status="REPAID",
            repayment={"amount_due": {"value": 1.1}, "due_date": datetime.date.fromisoformat("2023-01-15")},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/cash_advance/repayment/create", None, 1)


def test_protect_create_cash_advance_repayment_throws_unauthorized_error() -> None:
    """Test createCashAdvanceRepayment endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "protect.create_cash_advance_repayment.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_repayment(
            user={},
            client_advance_id="client_advance_id",
            status="REPAID",
            repayment={"amount_due": {"value": 1.1}, "due_date": datetime.date.fromisoformat("2023-01-15")},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/protect/cash_advance/repayment/create", None, 1)


def test_protect_create_cash_advance_repayment_throws_too_many_requests_error() -> None:
    """Test createCashAdvanceRepayment endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "protect.create_cash_advance_repayment.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_repayment(
            user={},
            client_advance_id="client_advance_id",
            status="REPAID",
            repayment={"amount_due": {"value": 1.1}, "due_date": datetime.date.fromisoformat("2023-01-15")},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/protect/cash_advance/repayment/create", None, 1)


def test_protect_create_cash_advance_repayment_throws_internal_server_error() -> None:
    """Test createCashAdvanceRepayment endpoint error response (InternalServerError) with WireMock"""
    test_id = "protect.create_cash_advance_repayment.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_repayment(
            user={},
            client_advance_id="client_advance_id",
            status="REPAID",
            repayment={"amount_due": {"value": 1.1}, "due_date": datetime.date.fromisoformat("2023-01-15")},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/cash_advance/repayment/create", None, 1)


def test_protect_create_cash_advance_repayment_throws_client_request_error() -> None:
    """Test createCashAdvanceRepayment endpoint error response (ClientRequestError) with WireMock"""
    test_id = "protect.create_cash_advance_repayment.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_repayment(
            user={},
            client_advance_id="client_advance_id",
            status="REPAID",
            repayment={"amount_due": {"value": 1.1}, "due_date": datetime.date.fromisoformat("2023-01-15")},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/cash_advance/repayment/create", None, 1)


def test_protect_create_cash_advance_repayment_throws_server_error() -> None:
    """Test createCashAdvanceRepayment endpoint error response (ServerError) with WireMock"""
    test_id = "protect.create_cash_advance_repayment.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.create_cash_advance_repayment(
            user={},
            client_advance_id="client_advance_id",
            status="REPAID",
            repayment={"amount_due": {"value": 1.1}, "due_date": datetime.date.fromisoformat("2023-01-15")},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/cash_advance/repayment/create", None, 1)


def test_protect_upload_cash_advance_feedback() -> None:
    """Test uploadCashAdvanceFeedback endpoint with WireMock"""
    test_id = "protect.upload_cash_advance_feedback.0"
    client = get_client(test_id)
    client.protect.upload_cash_advance_feedback(
        feedback_type="DECISION",
        file="file",
    )
    verify_request_count(test_id, "POST", "/protect/cash_advance/feedback/upload", None, 1)


def test_protect_upload_cash_advance_feedback_throws_bad_request_error() -> None:
    """Test uploadCashAdvanceFeedback endpoint error response (BadRequestError) with WireMock"""
    test_id = "protect.upload_cash_advance_feedback.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.upload_cash_advance_feedback(
            feedback_type="DECISION",
            file="file",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/cash_advance/feedback/upload", None, 1)


def test_protect_upload_cash_advance_feedback_throws_unauthorized_error() -> None:
    """Test uploadCashAdvanceFeedback endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "protect.upload_cash_advance_feedback.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.upload_cash_advance_feedback(
            feedback_type="DECISION",
            file="file",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/protect/cash_advance/feedback/upload", None, 1)


def test_protect_upload_cash_advance_feedback_throws_too_many_requests_error() -> None:
    """Test uploadCashAdvanceFeedback endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "protect.upload_cash_advance_feedback.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.upload_cash_advance_feedback(
            feedback_type="DECISION",
            file="file",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/protect/cash_advance/feedback/upload", None, 1)


def test_protect_upload_cash_advance_feedback_throws_internal_server_error() -> None:
    """Test uploadCashAdvanceFeedback endpoint error response (InternalServerError) with WireMock"""
    test_id = "protect.upload_cash_advance_feedback.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.upload_cash_advance_feedback(
            feedback_type="DECISION",
            file="file",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/cash_advance/feedback/upload", None, 1)


def test_protect_upload_cash_advance_feedback_throws_client_request_error() -> None:
    """Test uploadCashAdvanceFeedback endpoint error response (ClientRequestError) with WireMock"""
    test_id = "protect.upload_cash_advance_feedback.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.upload_cash_advance_feedback(
            feedback_type="DECISION",
            file="file",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/cash_advance/feedback/upload", None, 1)


def test_protect_upload_cash_advance_feedback_throws_server_error() -> None:
    """Test uploadCashAdvanceFeedback endpoint error response (ServerError) with WireMock"""
    test_id = "protect.upload_cash_advance_feedback.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.upload_cash_advance_feedback(
            feedback_type="DECISION",
            file="file",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/cash_advance/feedback/upload", None, 1)


def test_protect_compute() -> None:
    """Test compute endpoint with WireMock"""
    test_id = "protect.compute.0"
    client = get_client(test_id)
    client.protect.compute(
        model="model",
        user={},
    )
    verify_request_count(test_id, "POST", "/protect/compute", None, 1)


def test_protect_compute_throws_bad_request_error() -> None:
    """Test compute endpoint error response (BadRequestError) with WireMock"""
    test_id = "protect.compute.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.compute(
            model="model",
            user={},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/compute", None, 1)


def test_protect_compute_throws_unauthorized_error() -> None:
    """Test compute endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "protect.compute.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.compute(
            model="model",
            user={},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/protect/compute", None, 1)


def test_protect_compute_throws_too_many_requests_error() -> None:
    """Test compute endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "protect.compute.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.compute(
            model="model",
            user={},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/protect/compute", None, 1)


def test_protect_compute_throws_internal_server_error() -> None:
    """Test compute endpoint error response (InternalServerError) with WireMock"""
    test_id = "protect.compute.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.compute(
            model="model",
            user={},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/compute", None, 1)


def test_protect_compute_throws_client_request_error() -> None:
    """Test compute endpoint error response (ClientRequestError) with WireMock"""
    test_id = "protect.compute.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.compute(
            model="model",
            user={},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/compute", None, 1)


def test_protect_compute_throws_server_error() -> None:
    """Test compute endpoint error response (ServerError) with WireMock"""
    test_id = "protect.compute.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.compute(
            model="model",
            user={},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/compute", None, 1)


def test_protect_send_event() -> None:
    """Test sendEvent endpoint with WireMock"""
    test_id = "protect.send_event.0"
    client = get_client(test_id)
    client.protect.send_event(
        event=None,
    )
    verify_request_count(test_id, "POST", "/protect/event/send", None, 1)


def test_protect_send_event_throws_bad_request_error() -> None:
    """Test sendEvent endpoint error response (BadRequestError) with WireMock"""
    test_id = "protect.send_event.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.send_event(
            event=None,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/event/send", None, 1)


def test_protect_send_event_throws_unauthorized_error() -> None:
    """Test sendEvent endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "protect.send_event.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.send_event(
            event=None,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/protect/event/send", None, 1)


def test_protect_send_event_throws_too_many_requests_error() -> None:
    """Test sendEvent endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "protect.send_event.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.send_event(
            event=None,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/protect/event/send", None, 1)


def test_protect_send_event_throws_internal_server_error() -> None:
    """Test sendEvent endpoint error response (InternalServerError) with WireMock"""
    test_id = "protect.send_event.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.send_event(
            event=None,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/event/send", None, 1)


def test_protect_send_event_throws_client_request_error() -> None:
    """Test sendEvent endpoint error response (ClientRequestError) with WireMock"""
    test_id = "protect.send_event.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.send_event(
            event=None,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/event/send", None, 1)


def test_protect_send_event_throws_server_error() -> None:
    """Test sendEvent endpoint error response (ServerError) with WireMock"""
    test_id = "protect.send_event.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.send_event(
            event=None,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/event/send", None, 1)


def test_protect_get_event() -> None:
    """Test getEvent endpoint with WireMock"""
    test_id = "protect.get_event.0"
    client = get_client(test_id)
    client.protect.get_event(
        event_id="event_id",
    )
    verify_request_count(test_id, "POST", "/protect/event/get", None, 1)


def test_protect_get_event_throws_bad_request_error() -> None:
    """Test getEvent endpoint error response (BadRequestError) with WireMock"""
    test_id = "protect.get_event.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_event(
            event_id="event_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/event/get", None, 1)


def test_protect_get_event_throws_unauthorized_error() -> None:
    """Test getEvent endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "protect.get_event.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_event(
            event_id="event_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/protect/event/get", None, 1)


def test_protect_get_event_throws_too_many_requests_error() -> None:
    """Test getEvent endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "protect.get_event.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_event(
            event_id="event_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/protect/event/get", None, 1)


def test_protect_get_event_throws_internal_server_error() -> None:
    """Test getEvent endpoint error response (InternalServerError) with WireMock"""
    test_id = "protect.get_event.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_event(
            event_id="event_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/event/get", None, 1)


def test_protect_get_event_throws_client_request_error() -> None:
    """Test getEvent endpoint error response (ClientRequestError) with WireMock"""
    test_id = "protect.get_event.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_event(
            event_id="event_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/protect/event/get", None, 1)


def test_protect_get_event_throws_server_error() -> None:
    """Test getEvent endpoint error response (ServerError) with WireMock"""
    test_id = "protect.get_event.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.protect.get_event(
            event_id="event_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/protect/event/get", None, 1)
