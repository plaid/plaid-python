import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_checkReport_get_income_insights() -> None:
    """Test getIncomeInsights endpoint with WireMock"""
    test_id = "check_report.get_income_insights.0"
    client = get_client(test_id)
    client.check_report.get_income_insights()
    verify_request_count(test_id, "POST", "/cra/check_report/income_insights/get", None, 1)


def test_checkReport_get_income_insights_throws_bad_request_error() -> None:
    """Test getIncomeInsights endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.get_income_insights.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_income_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/income_insights/get", None, 1)


def test_checkReport_get_income_insights_throws_unauthorized_error() -> None:
    """Test getIncomeInsights endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.get_income_insights.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_income_insights()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/income_insights/get", None, 1)


def test_checkReport_get_income_insights_throws_too_many_requests_error() -> None:
    """Test getIncomeInsights endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.get_income_insights.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_income_insights()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/income_insights/get", None, 1)


def test_checkReport_get_income_insights_throws_internal_server_error() -> None:
    """Test getIncomeInsights endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.get_income_insights.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_income_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/income_insights/get", None, 1)


def test_checkReport_get_income_insights_throws_client_request_error() -> None:
    """Test getIncomeInsights endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.get_income_insights.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_income_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/income_insights/get", None, 1)


def test_checkReport_get_income_insights_throws_server_error() -> None:
    """Test getIncomeInsights endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.get_income_insights.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_income_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/income_insights/get", None, 1)


def test_checkReport_get_base_report() -> None:
    """Test getBaseReport endpoint with WireMock"""
    test_id = "check_report.get_base_report.0"
    client = get_client(test_id)
    client.check_report.get_base_report()
    verify_request_count(test_id, "POST", "/cra/check_report/base_report/get", None, 1)


def test_checkReport_get_base_report_throws_bad_request_error() -> None:
    """Test getBaseReport endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.get_base_report.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_base_report()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/base_report/get", None, 1)


def test_checkReport_get_base_report_throws_unauthorized_error() -> None:
    """Test getBaseReport endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.get_base_report.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_base_report()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/base_report/get", None, 1)


def test_checkReport_get_base_report_throws_too_many_requests_error() -> None:
    """Test getBaseReport endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.get_base_report.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_base_report()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/base_report/get", None, 1)


def test_checkReport_get_base_report_throws_internal_server_error() -> None:
    """Test getBaseReport endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.get_base_report.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_base_report()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/base_report/get", None, 1)


def test_checkReport_get_base_report_throws_client_request_error() -> None:
    """Test getBaseReport endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.get_base_report.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_base_report()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/base_report/get", None, 1)


def test_checkReport_get_base_report_throws_server_error() -> None:
    """Test getBaseReport endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.get_base_report.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_base_report()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/base_report/get", None, 1)


def test_checkReport_get_pdf() -> None:
    """Test getPdf endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.get_pdf.0"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_pdf():
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/pdf/get", None, 1)


def test_checkReport_get_pdf_throws_unauthorized_error() -> None:
    """Test getPdf endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.get_pdf.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_pdf():
            pass
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/pdf/get", None, 1)


def test_checkReport_get_pdf_throws_too_many_requests_error() -> None:
    """Test getPdf endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.get_pdf.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_pdf():
            pass
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/pdf/get", None, 1)


def test_checkReport_get_pdf_throws_internal_server_error() -> None:
    """Test getPdf endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.get_pdf.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_pdf():
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/pdf/get", None, 1)


def test_checkReport_get_pdf_throws_client_request_error() -> None:
    """Test getPdf endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.get_pdf.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_pdf():
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/pdf/get", None, 1)


def test_checkReport_get_pdf_throws_server_error() -> None:
    """Test getPdf endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.get_pdf.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_pdf():
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/pdf/get", None, 1)


def test_checkReport_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "check_report.create.0"
    client = get_client(test_id)
    client.check_report.create(
        webhook="webhook",
        days_requested=1,
        consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
    )
    verify_request_count(test_id, "POST", "/cra/check_report/create", None, 1)


def test_checkReport_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.create(
            webhook="webhook",
            days_requested=731,
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/create", None, 1)


def test_checkReport_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.create(
            webhook="webhook",
            days_requested=731,
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/create", None, 1)


def test_checkReport_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.create(
            webhook="webhook",
            days_requested=731,
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/create", None, 1)


def test_checkReport_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.create(
            webhook="webhook",
            days_requested=731,
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/create", None, 1)


def test_checkReport_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.create(
            webhook="webhook",
            days_requested=731,
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/create", None, 1)


def test_checkReport_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.create(
            webhook="webhook",
            days_requested=731,
            consumer_report_permissible_purpose="ACCOUNT_REVIEW_CREDIT",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/create", None, 1)


def test_checkReport_get_partner_insights() -> None:
    """Test getPartnerInsights endpoint with WireMock"""
    test_id = "check_report.get_partner_insights.0"
    client = get_client(test_id)
    client.check_report.get_partner_insights()
    verify_request_count(test_id, "POST", "/cra/check_report/partner_insights/get", None, 1)


def test_checkReport_get_partner_insights_throws_bad_request_error() -> None:
    """Test getPartnerInsights endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.get_partner_insights.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_partner_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/partner_insights/get", None, 1)


def test_checkReport_get_partner_insights_throws_unauthorized_error() -> None:
    """Test getPartnerInsights endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.get_partner_insights.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_partner_insights()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/partner_insights/get", None, 1)


def test_checkReport_get_partner_insights_throws_too_many_requests_error() -> None:
    """Test getPartnerInsights endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.get_partner_insights.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_partner_insights()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/partner_insights/get", None, 1)


def test_checkReport_get_partner_insights_throws_internal_server_error() -> None:
    """Test getPartnerInsights endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.get_partner_insights.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_partner_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/partner_insights/get", None, 1)


def test_checkReport_get_partner_insights_throws_client_request_error() -> None:
    """Test getPartnerInsights endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.get_partner_insights.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_partner_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/partner_insights/get", None, 1)


def test_checkReport_get_partner_insights_throws_server_error() -> None:
    """Test getPartnerInsights endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.get_partner_insights.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_partner_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/partner_insights/get", None, 1)


def test_checkReport_get_cashflow_insights() -> None:
    """Test getCashflowInsights endpoint with WireMock"""
    test_id = "check_report.get_cashflow_insights.0"
    client = get_client(test_id)
    client.check_report.get_cashflow_insights()
    verify_request_count(test_id, "POST", "/cra/check_report/cashflow_insights/get", None, 1)


def test_checkReport_get_cashflow_insights_throws_bad_request_error() -> None:
    """Test getCashflowInsights endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.get_cashflow_insights.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_cashflow_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/cashflow_insights/get", None, 1)


def test_checkReport_get_cashflow_insights_throws_unauthorized_error() -> None:
    """Test getCashflowInsights endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.get_cashflow_insights.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_cashflow_insights()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/cashflow_insights/get", None, 1)


def test_checkReport_get_cashflow_insights_throws_too_many_requests_error() -> None:
    """Test getCashflowInsights endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.get_cashflow_insights.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_cashflow_insights()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/cashflow_insights/get", None, 1)


def test_checkReport_get_cashflow_insights_throws_internal_server_error() -> None:
    """Test getCashflowInsights endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.get_cashflow_insights.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_cashflow_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/cashflow_insights/get", None, 1)


def test_checkReport_get_cashflow_insights_throws_client_request_error() -> None:
    """Test getCashflowInsights endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.get_cashflow_insights.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_cashflow_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/cashflow_insights/get", None, 1)


def test_checkReport_get_cashflow_insights_throws_server_error() -> None:
    """Test getCashflowInsights endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.get_cashflow_insights.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_cashflow_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/cashflow_insights/get", None, 1)


def test_checkReport_get_lend_score() -> None:
    """Test getLendScore endpoint with WireMock"""
    test_id = "check_report.get_lend_score.0"
    client = get_client(test_id)
    client.check_report.get_lend_score()
    verify_request_count(test_id, "POST", "/cra/check_report/lend_score/get", None, 1)


def test_checkReport_get_lend_score_throws_bad_request_error() -> None:
    """Test getLendScore endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.get_lend_score.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_lend_score()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/lend_score/get", None, 1)


def test_checkReport_get_lend_score_throws_unauthorized_error() -> None:
    """Test getLendScore endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.get_lend_score.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_lend_score()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/lend_score/get", None, 1)


def test_checkReport_get_lend_score_throws_too_many_requests_error() -> None:
    """Test getLendScore endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.get_lend_score.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_lend_score()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/lend_score/get", None, 1)


def test_checkReport_get_lend_score_throws_internal_server_error() -> None:
    """Test getLendScore endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.get_lend_score.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_lend_score()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/lend_score/get", None, 1)


def test_checkReport_get_lend_score_throws_client_request_error() -> None:
    """Test getLendScore endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.get_lend_score.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_lend_score()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/lend_score/get", None, 1)


def test_checkReport_get_lend_score_throws_server_error() -> None:
    """Test getLendScore endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.get_lend_score.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_lend_score()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/lend_score/get", None, 1)


def test_checkReport_get_network_insights() -> None:
    """Test getNetworkInsights endpoint with WireMock"""
    test_id = "check_report.get_network_insights.0"
    client = get_client(test_id)
    client.check_report.get_network_insights()
    verify_request_count(test_id, "POST", "/cra/check_report/network_insights/get", None, 1)


def test_checkReport_get_network_insights_throws_bad_request_error() -> None:
    """Test getNetworkInsights endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.get_network_insights.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_network_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/network_insights/get", None, 1)


def test_checkReport_get_network_insights_throws_unauthorized_error() -> None:
    """Test getNetworkInsights endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.get_network_insights.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_network_insights()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/network_insights/get", None, 1)


def test_checkReport_get_network_insights_throws_too_many_requests_error() -> None:
    """Test getNetworkInsights endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.get_network_insights.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_network_insights()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/network_insights/get", None, 1)


def test_checkReport_get_network_insights_throws_internal_server_error() -> None:
    """Test getNetworkInsights endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.get_network_insights.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_network_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/network_insights/get", None, 1)


def test_checkReport_get_network_insights_throws_client_request_error() -> None:
    """Test getNetworkInsights endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.get_network_insights.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_network_insights()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/network_insights/get", None, 1)


def test_checkReport_get_network_insights_throws_server_error() -> None:
    """Test getNetworkInsights endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.get_network_insights.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_network_insights()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/network_insights/get", None, 1)


def test_checkReport_get_verification() -> None:
    """Test getVerification endpoint with WireMock"""
    test_id = "check_report.get_verification.0"
    client = get_client(test_id)
    client.check_report.get_verification(
        reports_requested=["VOA"],
    )
    verify_request_count(test_id, "POST", "/cra/check_report/verification/get", None, 1)


def test_checkReport_get_verification_throws_bad_request_error() -> None:
    """Test getVerification endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.get_verification.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_verification(
            reports_requested=["VOA", "VOA"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/verification/get", None, 1)


def test_checkReport_get_verification_throws_unauthorized_error() -> None:
    """Test getVerification endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.get_verification.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_verification(
            reports_requested=["VOA", "VOA"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/verification/get", None, 1)


def test_checkReport_get_verification_throws_too_many_requests_error() -> None:
    """Test getVerification endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.get_verification.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_verification(
            reports_requested=["VOA", "VOA"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/verification/get", None, 1)


def test_checkReport_get_verification_throws_internal_server_error() -> None:
    """Test getVerification endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.get_verification.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_verification(
            reports_requested=["VOA", "VOA"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/verification/get", None, 1)


def test_checkReport_get_verification_throws_client_request_error() -> None:
    """Test getVerification endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.get_verification.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_verification(
            reports_requested=["VOA", "VOA"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/verification/get", None, 1)


def test_checkReport_get_verification_throws_server_error() -> None:
    """Test getVerification endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.get_verification.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.check_report.get_verification(
            reports_requested=["VOA", "VOA"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/verification/get", None, 1)


def test_checkReport_get_verification_pdf() -> None:
    """Test getVerificationPdf endpoint error response (BadRequestError) with WireMock"""
    test_id = "check_report.get_verification_pdf.0"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_verification_pdf():
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/verification/pdf/get", None, 1)


def test_checkReport_get_verification_pdf_throws_unauthorized_error() -> None:
    """Test getVerificationPdf endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "check_report.get_verification_pdf.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_verification_pdf():
            pass
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/cra/check_report/verification/pdf/get", None, 1)


def test_checkReport_get_verification_pdf_throws_too_many_requests_error() -> None:
    """Test getVerificationPdf endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "check_report.get_verification_pdf.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_verification_pdf():
            pass
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/cra/check_report/verification/pdf/get", None, 1)


def test_checkReport_get_verification_pdf_throws_internal_server_error() -> None:
    """Test getVerificationPdf endpoint error response (InternalServerError) with WireMock"""
    test_id = "check_report.get_verification_pdf.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_verification_pdf():
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/verification/pdf/get", None, 1)


def test_checkReport_get_verification_pdf_throws_client_request_error() -> None:
    """Test getVerificationPdf endpoint error response (ClientRequestError) with WireMock"""
    test_id = "check_report.get_verification_pdf.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_verification_pdf():
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/cra/check_report/verification/pdf/get", None, 1)


def test_checkReport_get_verification_pdf_throws_server_error() -> None:
    """Test getVerificationPdf endpoint error response (ServerError) with WireMock"""
    test_id = "check_report.get_verification_pdf.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.check_report.get_verification_pdf():
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/cra/check_report/verification/pdf/get", None, 1)
