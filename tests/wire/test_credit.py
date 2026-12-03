import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_credit_update_audit_copy_token() -> None:
    """Test updateAuditCopyToken endpoint with WireMock"""
    test_id = "credit.update_audit_copy_token.0"
    client = get_client(test_id)
    client.credit.update_audit_copy_token(
        audit_copy_token="audit_copy_token",
        report_tokens=["report_tokens"],
    )
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/update", None, 1)


def test_credit_update_audit_copy_token_throws_bad_request_error() -> None:
    """Test updateAuditCopyToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.update_audit_copy_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_audit_copy_token(
            audit_copy_token="audit_copy_token",
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/update", None, 1)


def test_credit_update_audit_copy_token_throws_unauthorized_error() -> None:
    """Test updateAuditCopyToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.update_audit_copy_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_audit_copy_token(
            audit_copy_token="audit_copy_token",
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/update", None, 1)


def test_credit_update_audit_copy_token_throws_too_many_requests_error() -> None:
    """Test updateAuditCopyToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.update_audit_copy_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_audit_copy_token(
            audit_copy_token="audit_copy_token",
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/update", None, 1)


def test_credit_update_audit_copy_token_throws_internal_server_error() -> None:
    """Test updateAuditCopyToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.update_audit_copy_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_audit_copy_token(
            audit_copy_token="audit_copy_token",
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/update", None, 1)


def test_credit_update_audit_copy_token_throws_client_request_error() -> None:
    """Test updateAuditCopyToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.update_audit_copy_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_audit_copy_token(
            audit_copy_token="audit_copy_token",
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/update", None, 1)


def test_credit_update_audit_copy_token_throws_server_error() -> None:
    """Test updateAuditCopyToken endpoint error response (ServerError) with WireMock"""
    test_id = "credit.update_audit_copy_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_audit_copy_token(
            audit_copy_token="audit_copy_token",
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/update", None, 1)


def test_credit_get_sessions() -> None:
    """Test getSessions endpoint with WireMock"""
    test_id = "credit.get_sessions.0"
    client = get_client(test_id)
    client.credit.get_sessions()
    verify_request_count(test_id, "POST", "/credit/sessions/get", None, 1)


def test_credit_get_sessions_throws_bad_request_error() -> None:
    """Test getSessions endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_sessions.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_sessions()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/sessions/get", None, 1)


def test_credit_get_sessions_throws_unauthorized_error() -> None:
    """Test getSessions endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_sessions.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_sessions()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/sessions/get", None, 1)


def test_credit_get_sessions_throws_too_many_requests_error() -> None:
    """Test getSessions endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_sessions.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_sessions()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/sessions/get", None, 1)


def test_credit_get_sessions_throws_internal_server_error() -> None:
    """Test getSessions endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_sessions.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_sessions()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/sessions/get", None, 1)


def test_credit_get_sessions_throws_client_request_error() -> None:
    """Test getSessions endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_sessions.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_sessions()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/sessions/get", None, 1)


def test_credit_get_sessions_throws_server_error() -> None:
    """Test getSessions endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_sessions.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_sessions()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/sessions/get", None, 1)


def test_credit_create_audit_copy_token() -> None:
    """Test createAuditCopyToken endpoint with WireMock"""
    test_id = "credit.create_audit_copy_token.0"
    client = get_client(test_id)
    client.credit.create_audit_copy_token(
        report_tokens=["report_tokens"],
    )
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/create", None, 1)


def test_credit_create_audit_copy_token_throws_bad_request_error() -> None:
    """Test createAuditCopyToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.create_audit_copy_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_audit_copy_token(
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/create", None, 1)


def test_credit_create_audit_copy_token_throws_unauthorized_error() -> None:
    """Test createAuditCopyToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.create_audit_copy_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_audit_copy_token(
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/create", None, 1)


def test_credit_create_audit_copy_token_throws_too_many_requests_error() -> None:
    """Test createAuditCopyToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.create_audit_copy_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_audit_copy_token(
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/create", None, 1)


def test_credit_create_audit_copy_token_throws_internal_server_error() -> None:
    """Test createAuditCopyToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.create_audit_copy_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_audit_copy_token(
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/create", None, 1)


def test_credit_create_audit_copy_token_throws_client_request_error() -> None:
    """Test createAuditCopyToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.create_audit_copy_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_audit_copy_token(
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/create", None, 1)


def test_credit_create_audit_copy_token_throws_server_error() -> None:
    """Test createAuditCopyToken endpoint error response (ServerError) with WireMock"""
    test_id = "credit.create_audit_copy_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_audit_copy_token(
            report_tokens=["report_tokens", "report_tokens"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/create", None, 1)


def test_credit_remove_audit_copy_token() -> None:
    """Test removeAuditCopyToken endpoint with WireMock"""
    test_id = "credit.remove_audit_copy_token.0"
    client = get_client(test_id)
    client.credit.remove_audit_copy_token(
        audit_copy_token="audit_copy_token",
    )
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/remove", None, 1)


def test_credit_remove_audit_copy_token_throws_bad_request_error() -> None:
    """Test removeAuditCopyToken endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.remove_audit_copy_token.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_audit_copy_token(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/remove", None, 1)


def test_credit_remove_audit_copy_token_throws_unauthorized_error() -> None:
    """Test removeAuditCopyToken endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.remove_audit_copy_token.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_audit_copy_token(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/remove", None, 1)


def test_credit_remove_audit_copy_token_throws_too_many_requests_error() -> None:
    """Test removeAuditCopyToken endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.remove_audit_copy_token.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_audit_copy_token(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/remove", None, 1)


def test_credit_remove_audit_copy_token_throws_internal_server_error() -> None:
    """Test removeAuditCopyToken endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.remove_audit_copy_token.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_audit_copy_token(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/remove", None, 1)


def test_credit_remove_audit_copy_token_throws_client_request_error() -> None:
    """Test removeAuditCopyToken endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.remove_audit_copy_token.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_audit_copy_token(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/remove", None, 1)


def test_credit_remove_audit_copy_token_throws_server_error() -> None:
    """Test removeAuditCopyToken endpoint error response (ServerError) with WireMock"""
    test_id = "credit.remove_audit_copy_token.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_audit_copy_token(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/audit_copy_token/remove", None, 1)


def test_credit_get_asset_report_freddie_mac() -> None:
    """Test getAssetReportFreddieMac endpoint with WireMock"""
    test_id = "credit.get_asset_report_freddie_mac.0"
    client = get_client(test_id)
    client.credit.get_asset_report_freddie_mac(
        audit_copy_token="audit_copy_token",
    )
    verify_request_count(test_id, "POST", "/credit/asset_report/freddie_mac/get", None, 1)


def test_credit_get_asset_report_freddie_mac_throws_bad_request_error() -> None:
    """Test getAssetReportFreddieMac endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_asset_report_freddie_mac.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_asset_report_freddie_mac(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/asset_report/freddie_mac/get", None, 1)


def test_credit_get_asset_report_freddie_mac_throws_unauthorized_error() -> None:
    """Test getAssetReportFreddieMac endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_asset_report_freddie_mac.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_asset_report_freddie_mac(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/asset_report/freddie_mac/get", None, 1)


def test_credit_get_asset_report_freddie_mac_throws_too_many_requests_error() -> None:
    """Test getAssetReportFreddieMac endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_asset_report_freddie_mac.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_asset_report_freddie_mac(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/asset_report/freddie_mac/get", None, 1)


def test_credit_get_asset_report_freddie_mac_throws_internal_server_error() -> None:
    """Test getAssetReportFreddieMac endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_asset_report_freddie_mac.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_asset_report_freddie_mac(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/asset_report/freddie_mac/get", None, 1)


def test_credit_get_asset_report_freddie_mac_throws_client_request_error() -> None:
    """Test getAssetReportFreddieMac endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_asset_report_freddie_mac.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_asset_report_freddie_mac(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/asset_report/freddie_mac/get", None, 1)


def test_credit_get_asset_report_freddie_mac_throws_server_error() -> None:
    """Test getAssetReportFreddieMac endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_asset_report_freddie_mac.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_asset_report_freddie_mac(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/asset_report/freddie_mac/get", None, 1)


def test_credit_get_freddie_mac_reports() -> None:
    """Test getFreddieMacReports endpoint with WireMock"""
    test_id = "credit.get_freddie_mac_reports.0"
    client = get_client(test_id)
    client.credit.get_freddie_mac_reports(
        audit_copy_token="audit_copy_token",
    )
    verify_request_count(test_id, "POST", "/credit/freddie_mac/reports/get", None, 1)


def test_credit_get_freddie_mac_reports_throws_bad_request_error() -> None:
    """Test getFreddieMacReports endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_freddie_mac_reports.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_freddie_mac_reports(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/freddie_mac/reports/get", None, 1)


def test_credit_get_freddie_mac_reports_throws_unauthorized_error() -> None:
    """Test getFreddieMacReports endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_freddie_mac_reports.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_freddie_mac_reports(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/freddie_mac/reports/get", None, 1)


def test_credit_get_freddie_mac_reports_throws_too_many_requests_error() -> None:
    """Test getFreddieMacReports endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_freddie_mac_reports.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_freddie_mac_reports(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/freddie_mac/reports/get", None, 1)


def test_credit_get_freddie_mac_reports_throws_internal_server_error() -> None:
    """Test getFreddieMacReports endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_freddie_mac_reports.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_freddie_mac_reports(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/freddie_mac/reports/get", None, 1)


def test_credit_get_freddie_mac_reports_throws_client_request_error() -> None:
    """Test getFreddieMacReports endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_freddie_mac_reports.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_freddie_mac_reports(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/freddie_mac/reports/get", None, 1)


def test_credit_get_freddie_mac_reports_throws_server_error() -> None:
    """Test getFreddieMacReports endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_freddie_mac_reports.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_freddie_mac_reports(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/freddie_mac/reports/get", None, 1)


def test_credit_get_bank_employment() -> None:
    """Test getBankEmployment endpoint with WireMock"""
    test_id = "credit.get_bank_employment.0"
    client = get_client(test_id)
    client.credit.get_bank_employment(
        user_token="user_token",
    )
    verify_request_count(test_id, "POST", "/beta/credit/v1/bank_employment/get", None, 1)


def test_credit_get_bank_employment_throws_bad_request_error() -> None:
    """Test getBankEmployment endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_bank_employment.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_employment(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/credit/v1/bank_employment/get", None, 1)


def test_credit_get_bank_employment_throws_unauthorized_error() -> None:
    """Test getBankEmployment endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_bank_employment.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_employment(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/beta/credit/v1/bank_employment/get", None, 1)


def test_credit_get_bank_employment_throws_too_many_requests_error() -> None:
    """Test getBankEmployment endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_bank_employment.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_employment(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/beta/credit/v1/bank_employment/get", None, 1)


def test_credit_get_bank_employment_throws_internal_server_error() -> None:
    """Test getBankEmployment endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_bank_employment.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_employment(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/credit/v1/bank_employment/get", None, 1)


def test_credit_get_bank_employment_throws_client_request_error() -> None:
    """Test getBankEmployment endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_bank_employment.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_employment(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/beta/credit/v1/bank_employment/get", None, 1)


def test_credit_get_bank_employment_throws_server_error() -> None:
    """Test getBankEmployment endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_bank_employment.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_employment(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/beta/credit/v1/bank_employment/get", None, 1)


def test_credit_get_bank_income() -> None:
    """Test getBankIncome endpoint with WireMock"""
    test_id = "credit.get_bank_income.0"
    client = get_client(test_id)
    client.credit.get_bank_income()
    verify_request_count(test_id, "POST", "/credit/bank_income/get", None, 1)


def test_credit_get_bank_income_throws_bad_request_error() -> None:
    """Test getBankIncome endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_bank_income.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_income()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_income/get", None, 1)


def test_credit_get_bank_income_throws_unauthorized_error() -> None:
    """Test getBankIncome endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_bank_income.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_income()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/bank_income/get", None, 1)


def test_credit_get_bank_income_throws_too_many_requests_error() -> None:
    """Test getBankIncome endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_bank_income.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_income()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/bank_income/get", None, 1)


def test_credit_get_bank_income_throws_internal_server_error() -> None:
    """Test getBankIncome endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_bank_income.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_income()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_income/get", None, 1)


def test_credit_get_bank_income_throws_client_request_error() -> None:
    """Test getBankIncome endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_bank_income.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_income()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_income/get", None, 1)


def test_credit_get_bank_income_throws_server_error() -> None:
    """Test getBankIncome endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_bank_income.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_income()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_income/get", None, 1)


def test_credit_get_bank_income_pdf() -> None:
    """Test getBankIncomePdf endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_bank_income_pdf.0"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_bank_income_pdf():
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_income/pdf/get", None, 1)


def test_credit_get_bank_income_pdf_throws_unauthorized_error() -> None:
    """Test getBankIncomePdf endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_bank_income_pdf.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_bank_income_pdf():
            pass
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/bank_income/pdf/get", None, 1)


def test_credit_get_bank_income_pdf_throws_too_many_requests_error() -> None:
    """Test getBankIncomePdf endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_bank_income_pdf.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_bank_income_pdf():
            pass
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/bank_income/pdf/get", None, 1)


def test_credit_get_bank_income_pdf_throws_internal_server_error() -> None:
    """Test getBankIncomePdf endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_bank_income_pdf.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_bank_income_pdf():
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_income/pdf/get", None, 1)


def test_credit_get_bank_income_pdf_throws_client_request_error() -> None:
    """Test getBankIncomePdf endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_bank_income_pdf.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_bank_income_pdf():
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_income/pdf/get", None, 1)


def test_credit_get_bank_income_pdf_throws_server_error() -> None:
    """Test getBankIncomePdf endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_bank_income_pdf.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_bank_income_pdf():
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_income/pdf/get", None, 1)


def test_credit_refresh_bank_income() -> None:
    """Test refreshBankIncome endpoint with WireMock"""
    test_id = "credit.refresh_bank_income.0"
    client = get_client(test_id)
    client.credit.refresh_bank_income(
        user_token="user_token",
    )
    verify_request_count(test_id, "POST", "/credit/bank_income/refresh", None, 1)


def test_credit_refresh_bank_income_throws_bad_request_error() -> None:
    """Test refreshBankIncome endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.refresh_bank_income.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_bank_income(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_income/refresh", None, 1)


def test_credit_refresh_bank_income_throws_unauthorized_error() -> None:
    """Test refreshBankIncome endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.refresh_bank_income.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_bank_income(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/bank_income/refresh", None, 1)


def test_credit_refresh_bank_income_throws_too_many_requests_error() -> None:
    """Test refreshBankIncome endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.refresh_bank_income.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_bank_income(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/bank_income/refresh", None, 1)


def test_credit_refresh_bank_income_throws_internal_server_error() -> None:
    """Test refreshBankIncome endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.refresh_bank_income.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_bank_income(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_income/refresh", None, 1)


def test_credit_refresh_bank_income_throws_client_request_error() -> None:
    """Test refreshBankIncome endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.refresh_bank_income.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_bank_income(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_income/refresh", None, 1)


def test_credit_refresh_bank_income_throws_server_error() -> None:
    """Test refreshBankIncome endpoint error response (ServerError) with WireMock"""
    test_id = "credit.refresh_bank_income.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_bank_income(
            user_token="user_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_income/refresh", None, 1)


def test_credit_update_bank_income_webhook() -> None:
    """Test updateBankIncomeWebhook endpoint with WireMock"""
    test_id = "credit.update_bank_income_webhook.0"
    client = get_client(test_id)
    client.credit.update_bank_income_webhook(
        user_token="user_token",
        enable_webhooks=True,
    )
    verify_request_count(test_id, "POST", "/credit/bank_income/webhook/update", None, 1)


def test_credit_update_bank_income_webhook_throws_bad_request_error() -> None:
    """Test updateBankIncomeWebhook endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.update_bank_income_webhook.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_bank_income_webhook(
            user_token="user_token",
            enable_webhooks=True,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_income/webhook/update", None, 1)


def test_credit_update_bank_income_webhook_throws_unauthorized_error() -> None:
    """Test updateBankIncomeWebhook endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.update_bank_income_webhook.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_bank_income_webhook(
            user_token="user_token",
            enable_webhooks=True,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/bank_income/webhook/update", None, 1)


def test_credit_update_bank_income_webhook_throws_too_many_requests_error() -> None:
    """Test updateBankIncomeWebhook endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.update_bank_income_webhook.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_bank_income_webhook(
            user_token="user_token",
            enable_webhooks=True,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/bank_income/webhook/update", None, 1)


def test_credit_update_bank_income_webhook_throws_internal_server_error() -> None:
    """Test updateBankIncomeWebhook endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.update_bank_income_webhook.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_bank_income_webhook(
            user_token="user_token",
            enable_webhooks=True,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_income/webhook/update", None, 1)


def test_credit_update_bank_income_webhook_throws_client_request_error() -> None:
    """Test updateBankIncomeWebhook endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.update_bank_income_webhook.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_bank_income_webhook(
            user_token="user_token",
            enable_webhooks=True,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_income/webhook/update", None, 1)


def test_credit_update_bank_income_webhook_throws_server_error() -> None:
    """Test updateBankIncomeWebhook endpoint error response (ServerError) with WireMock"""
    test_id = "credit.update_bank_income_webhook.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_bank_income_webhook(
            user_token="user_token",
            enable_webhooks=True,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_income/webhook/update", None, 1)


def test_credit_update_payroll_income_parsing_config() -> None:
    """Test updatePayrollIncomeParsingConfig endpoint with WireMock"""
    test_id = "credit.update_payroll_income_parsing_config.0"
    client = get_client(test_id)
    client.credit.update_payroll_income_parsing_config(
        parsing_config=["ocr"],
    )
    verify_request_count(test_id, "POST", "/credit/payroll_income/parsing_config/update", None, 1)


def test_credit_update_payroll_income_parsing_config_throws_bad_request_error() -> None:
    """Test updatePayrollIncomeParsingConfig endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.update_payroll_income_parsing_config.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_payroll_income_parsing_config(
            parsing_config=["ocr", "ocr"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/parsing_config/update", None, 1)


def test_credit_update_payroll_income_parsing_config_throws_unauthorized_error() -> None:
    """Test updatePayrollIncomeParsingConfig endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.update_payroll_income_parsing_config.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_payroll_income_parsing_config(
            parsing_config=["ocr", "ocr"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/payroll_income/parsing_config/update", None, 1)


def test_credit_update_payroll_income_parsing_config_throws_too_many_requests_error() -> None:
    """Test updatePayrollIncomeParsingConfig endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.update_payroll_income_parsing_config.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_payroll_income_parsing_config(
            parsing_config=["ocr", "ocr"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/payroll_income/parsing_config/update", None, 1)


def test_credit_update_payroll_income_parsing_config_throws_internal_server_error() -> None:
    """Test updatePayrollIncomeParsingConfig endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.update_payroll_income_parsing_config.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_payroll_income_parsing_config(
            parsing_config=["ocr", "ocr"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/parsing_config/update", None, 1)


def test_credit_update_payroll_income_parsing_config_throws_client_request_error() -> None:
    """Test updatePayrollIncomeParsingConfig endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.update_payroll_income_parsing_config.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_payroll_income_parsing_config(
            parsing_config=["ocr", "ocr"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/parsing_config/update", None, 1)


def test_credit_update_payroll_income_parsing_config_throws_server_error() -> None:
    """Test updatePayrollIncomeParsingConfig endpoint error response (ServerError) with WireMock"""
    test_id = "credit.update_payroll_income_parsing_config.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.update_payroll_income_parsing_config(
            parsing_config=["ocr", "ocr"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/parsing_config/update", None, 1)


def test_credit_get_bank_statements_uploads() -> None:
    """Test getBankStatementsUploads endpoint with WireMock"""
    test_id = "credit.get_bank_statements_uploads.0"
    client = get_client(test_id)
    client.credit.get_bank_statements_uploads()
    verify_request_count(test_id, "POST", "/credit/bank_statements/uploads/get", None, 1)


def test_credit_get_bank_statements_uploads_throws_bad_request_error() -> None:
    """Test getBankStatementsUploads endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_bank_statements_uploads.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_statements_uploads()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_statements/uploads/get", None, 1)


def test_credit_get_bank_statements_uploads_throws_unauthorized_error() -> None:
    """Test getBankStatementsUploads endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_bank_statements_uploads.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_statements_uploads()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/bank_statements/uploads/get", None, 1)


def test_credit_get_bank_statements_uploads_throws_too_many_requests_error() -> None:
    """Test getBankStatementsUploads endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_bank_statements_uploads.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_statements_uploads()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/bank_statements/uploads/get", None, 1)


def test_credit_get_bank_statements_uploads_throws_internal_server_error() -> None:
    """Test getBankStatementsUploads endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_bank_statements_uploads.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_statements_uploads()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_statements/uploads/get", None, 1)


def test_credit_get_bank_statements_uploads_throws_client_request_error() -> None:
    """Test getBankStatementsUploads endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_bank_statements_uploads.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_statements_uploads()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/bank_statements/uploads/get", None, 1)


def test_credit_get_bank_statements_uploads_throws_server_error() -> None:
    """Test getBankStatementsUploads endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_bank_statements_uploads.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_bank_statements_uploads()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/bank_statements/uploads/get", None, 1)


def test_credit_get_payroll_income() -> None:
    """Test getPayrollIncome endpoint with WireMock"""
    test_id = "credit.get_payroll_income.0"
    client = get_client(test_id)
    client.credit.get_payroll_income()
    verify_request_count(test_id, "POST", "/credit/payroll_income/get", None, 1)


def test_credit_get_payroll_income_throws_bad_request_error() -> None:
    """Test getPayrollIncome endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_payroll_income.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/get", None, 1)


def test_credit_get_payroll_income_throws_unauthorized_error() -> None:
    """Test getPayrollIncome endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_payroll_income.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/payroll_income/get", None, 1)


def test_credit_get_payroll_income_throws_too_many_requests_error() -> None:
    """Test getPayrollIncome endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_payroll_income.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/payroll_income/get", None, 1)


def test_credit_get_payroll_income_throws_internal_server_error() -> None:
    """Test getPayrollIncome endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_payroll_income.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/get", None, 1)


def test_credit_get_payroll_income_throws_client_request_error() -> None:
    """Test getPayrollIncome endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_payroll_income.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/get", None, 1)


def test_credit_get_payroll_income_throws_server_error() -> None:
    """Test getPayrollIncome endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_payroll_income.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/get", None, 1)


def test_credit_get_payroll_income_risk_signals() -> None:
    """Test getPayrollIncomeRiskSignals endpoint with WireMock"""
    test_id = "credit.get_payroll_income_risk_signals.0"
    client = get_client(test_id)
    client.credit.get_payroll_income_risk_signals()
    verify_request_count(test_id, "POST", "/credit/payroll_income/risk_signals/get", None, 1)


def test_credit_get_payroll_income_risk_signals_throws_bad_request_error() -> None:
    """Test getPayrollIncomeRiskSignals endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_payroll_income_risk_signals.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income_risk_signals()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/risk_signals/get", None, 1)


def test_credit_get_payroll_income_risk_signals_throws_unauthorized_error() -> None:
    """Test getPayrollIncomeRiskSignals endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_payroll_income_risk_signals.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income_risk_signals()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/payroll_income/risk_signals/get", None, 1)


def test_credit_get_payroll_income_risk_signals_throws_too_many_requests_error() -> None:
    """Test getPayrollIncomeRiskSignals endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_payroll_income_risk_signals.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income_risk_signals()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/payroll_income/risk_signals/get", None, 1)


def test_credit_get_payroll_income_risk_signals_throws_internal_server_error() -> None:
    """Test getPayrollIncomeRiskSignals endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_payroll_income_risk_signals.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income_risk_signals()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/risk_signals/get", None, 1)


def test_credit_get_payroll_income_risk_signals_throws_client_request_error() -> None:
    """Test getPayrollIncomeRiskSignals endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_payroll_income_risk_signals.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income_risk_signals()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/risk_signals/get", None, 1)


def test_credit_get_payroll_income_risk_signals_throws_server_error() -> None:
    """Test getPayrollIncomeRiskSignals endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_payroll_income_risk_signals.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_payroll_income_risk_signals()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/risk_signals/get", None, 1)


def test_credit_precheck_payroll_income() -> None:
    """Test precheckPayrollIncome endpoint with WireMock"""
    test_id = "credit.precheck_payroll_income.0"
    client = get_client(test_id)
    client.credit.precheck_payroll_income()
    verify_request_count(test_id, "POST", "/credit/payroll_income/precheck", None, 1)


def test_credit_precheck_payroll_income_throws_bad_request_error() -> None:
    """Test precheckPayrollIncome endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.precheck_payroll_income.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.precheck_payroll_income()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/precheck", None, 1)


def test_credit_precheck_payroll_income_throws_unauthorized_error() -> None:
    """Test precheckPayrollIncome endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.precheck_payroll_income.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.precheck_payroll_income()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/payroll_income/precheck", None, 1)


def test_credit_precheck_payroll_income_throws_too_many_requests_error() -> None:
    """Test precheckPayrollIncome endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.precheck_payroll_income.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.precheck_payroll_income()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/payroll_income/precheck", None, 1)


def test_credit_precheck_payroll_income_throws_internal_server_error() -> None:
    """Test precheckPayrollIncome endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.precheck_payroll_income.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.precheck_payroll_income()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/precheck", None, 1)


def test_credit_precheck_payroll_income_throws_client_request_error() -> None:
    """Test precheckPayrollIncome endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.precheck_payroll_income.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.precheck_payroll_income()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/precheck", None, 1)


def test_credit_precheck_payroll_income_throws_server_error() -> None:
    """Test precheckPayrollIncome endpoint error response (ServerError) with WireMock"""
    test_id = "credit.precheck_payroll_income.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.precheck_payroll_income()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/precheck", None, 1)


def test_credit_get_employment() -> None:
    """Test getEmployment endpoint with WireMock"""
    test_id = "credit.get_employment.0"
    client = get_client(test_id)
    client.credit.get_employment()
    verify_request_count(test_id, "POST", "/credit/employment/get", None, 1)


def test_credit_get_employment_throws_bad_request_error() -> None:
    """Test getEmployment endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_employment.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_employment()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/employment/get", None, 1)


def test_credit_get_employment_throws_unauthorized_error() -> None:
    """Test getEmployment endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_employment.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_employment()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/employment/get", None, 1)


def test_credit_get_employment_throws_too_many_requests_error() -> None:
    """Test getEmployment endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_employment.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_employment()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/employment/get", None, 1)


def test_credit_get_employment_throws_internal_server_error() -> None:
    """Test getEmployment endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_employment.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_employment()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/employment/get", None, 1)


def test_credit_get_employment_throws_client_request_error() -> None:
    """Test getEmployment endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_employment.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_employment()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/employment/get", None, 1)


def test_credit_get_employment_throws_server_error() -> None:
    """Test getEmployment endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_employment.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_employment()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/employment/get", None, 1)


def test_credit_refresh_payroll_income() -> None:
    """Test refreshPayrollIncome endpoint with WireMock"""
    test_id = "credit.refresh_payroll_income.0"
    client = get_client(test_id)
    client.credit.refresh_payroll_income()
    verify_request_count(test_id, "POST", "/credit/payroll_income/refresh", None, 1)


def test_credit_refresh_payroll_income_throws_bad_request_error() -> None:
    """Test refreshPayrollIncome endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.refresh_payroll_income.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_payroll_income()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/refresh", None, 1)


def test_credit_refresh_payroll_income_throws_unauthorized_error() -> None:
    """Test refreshPayrollIncome endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.refresh_payroll_income.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_payroll_income()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/payroll_income/refresh", None, 1)


def test_credit_refresh_payroll_income_throws_too_many_requests_error() -> None:
    """Test refreshPayrollIncome endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.refresh_payroll_income.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_payroll_income()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/payroll_income/refresh", None, 1)


def test_credit_refresh_payroll_income_throws_internal_server_error() -> None:
    """Test refreshPayrollIncome endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.refresh_payroll_income.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_payroll_income()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/refresh", None, 1)


def test_credit_refresh_payroll_income_throws_client_request_error() -> None:
    """Test refreshPayrollIncome endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.refresh_payroll_income.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_payroll_income()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/payroll_income/refresh", None, 1)


def test_credit_refresh_payroll_income_throws_server_error() -> None:
    """Test refreshPayrollIncome endpoint error response (ServerError) with WireMock"""
    test_id = "credit.refresh_payroll_income.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_payroll_income()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/payroll_income/refresh", None, 1)


def test_credit_create_relay() -> None:
    """Test createRelay endpoint with WireMock"""
    test_id = "credit.create_relay.0"
    client = get_client(test_id)
    client.credit.create_relay(
        report_tokens=["report_tokens"],
        secondary_client_id="secondary_client_id",
    )
    verify_request_count(test_id, "POST", "/credit/relay/create", None, 1)


def test_credit_create_relay_throws_bad_request_error() -> None:
    """Test createRelay endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.create_relay.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_relay(
            report_tokens=["report_tokens", "report_tokens"],
            secondary_client_id="secondary_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/create", None, 1)


def test_credit_create_relay_throws_unauthorized_error() -> None:
    """Test createRelay endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.create_relay.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_relay(
            report_tokens=["report_tokens", "report_tokens"],
            secondary_client_id="secondary_client_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/relay/create", None, 1)


def test_credit_create_relay_throws_too_many_requests_error() -> None:
    """Test createRelay endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.create_relay.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_relay(
            report_tokens=["report_tokens", "report_tokens"],
            secondary_client_id="secondary_client_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/relay/create", None, 1)


def test_credit_create_relay_throws_internal_server_error() -> None:
    """Test createRelay endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.create_relay.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_relay(
            report_tokens=["report_tokens", "report_tokens"],
            secondary_client_id="secondary_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/create", None, 1)


def test_credit_create_relay_throws_client_request_error() -> None:
    """Test createRelay endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.create_relay.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_relay(
            report_tokens=["report_tokens", "report_tokens"],
            secondary_client_id="secondary_client_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/create", None, 1)


def test_credit_create_relay_throws_server_error() -> None:
    """Test createRelay endpoint error response (ServerError) with WireMock"""
    test_id = "credit.create_relay.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.create_relay(
            report_tokens=["report_tokens", "report_tokens"],
            secondary_client_id="secondary_client_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/create", None, 1)


def test_credit_get_relay() -> None:
    """Test getRelay endpoint with WireMock"""
    test_id = "credit.get_relay.0"
    client = get_client(test_id)
    client.credit.get_relay(
        relay_token="relay_token",
        report_type="asset",
    )
    verify_request_count(test_id, "POST", "/credit/relay/get", None, 1)


def test_credit_get_relay_throws_bad_request_error() -> None:
    """Test getRelay endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_relay.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/get", None, 1)


def test_credit_get_relay_throws_unauthorized_error() -> None:
    """Test getRelay endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_relay.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/relay/get", None, 1)


def test_credit_get_relay_throws_too_many_requests_error() -> None:
    """Test getRelay endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_relay.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/relay/get", None, 1)


def test_credit_get_relay_throws_internal_server_error() -> None:
    """Test getRelay endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_relay.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/get", None, 1)


def test_credit_get_relay_throws_client_request_error() -> None:
    """Test getRelay endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_relay.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/get", None, 1)


def test_credit_get_relay_throws_server_error() -> None:
    """Test getRelay endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_relay.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.get_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/get", None, 1)


def test_credit_get_relay_pdf() -> None:
    """Test getRelayPdf endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.get_relay_pdf.0"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_relay_pdf(
            relay_token="relay_token",
            report_type="asset",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/pdf/get", None, 1)


def test_credit_get_relay_pdf_throws_unauthorized_error() -> None:
    """Test getRelayPdf endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.get_relay_pdf.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_relay_pdf(
            relay_token="relay_token",
            report_type="asset",
        ):
            pass
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/relay/pdf/get", None, 1)


def test_credit_get_relay_pdf_throws_too_many_requests_error() -> None:
    """Test getRelayPdf endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.get_relay_pdf.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_relay_pdf(
            relay_token="relay_token",
            report_type="asset",
        ):
            pass
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/relay/pdf/get", None, 1)


def test_credit_get_relay_pdf_throws_internal_server_error() -> None:
    """Test getRelayPdf endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.get_relay_pdf.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_relay_pdf(
            relay_token="relay_token",
            report_type="asset",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/pdf/get", None, 1)


def test_credit_get_relay_pdf_throws_client_request_error() -> None:
    """Test getRelayPdf endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.get_relay_pdf.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_relay_pdf(
            relay_token="relay_token",
            report_type="asset",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/pdf/get", None, 1)


def test_credit_get_relay_pdf_throws_server_error() -> None:
    """Test getRelayPdf endpoint error response (ServerError) with WireMock"""
    test_id = "credit.get_relay_pdf.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.credit.get_relay_pdf(
            relay_token="relay_token",
            report_type="asset",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/pdf/get", None, 1)


def test_credit_refresh_relay() -> None:
    """Test refreshRelay endpoint with WireMock"""
    test_id = "credit.refresh_relay.0"
    client = get_client(test_id)
    client.credit.refresh_relay(
        relay_token="relay_token",
        report_type="asset",
    )
    verify_request_count(test_id, "POST", "/credit/relay/refresh", None, 1)


def test_credit_refresh_relay_throws_bad_request_error() -> None:
    """Test refreshRelay endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.refresh_relay.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/refresh", None, 1)


def test_credit_refresh_relay_throws_unauthorized_error() -> None:
    """Test refreshRelay endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.refresh_relay.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/relay/refresh", None, 1)


def test_credit_refresh_relay_throws_too_many_requests_error() -> None:
    """Test refreshRelay endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.refresh_relay.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/relay/refresh", None, 1)


def test_credit_refresh_relay_throws_internal_server_error() -> None:
    """Test refreshRelay endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.refresh_relay.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/refresh", None, 1)


def test_credit_refresh_relay_throws_client_request_error() -> None:
    """Test refreshRelay endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.refresh_relay.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/refresh", None, 1)


def test_credit_refresh_relay_throws_server_error() -> None:
    """Test refreshRelay endpoint error response (ServerError) with WireMock"""
    test_id = "credit.refresh_relay.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.refresh_relay(
            relay_token="relay_token",
            report_type="asset",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/refresh", None, 1)


def test_credit_remove_relay() -> None:
    """Test removeRelay endpoint with WireMock"""
    test_id = "credit.remove_relay.0"
    client = get_client(test_id)
    client.credit.remove_relay(
        relay_token="relay_token",
    )
    verify_request_count(test_id, "POST", "/credit/relay/remove", None, 1)


def test_credit_remove_relay_throws_bad_request_error() -> None:
    """Test removeRelay endpoint error response (BadRequestError) with WireMock"""
    test_id = "credit.remove_relay.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_relay(
            relay_token="relay_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/remove", None, 1)


def test_credit_remove_relay_throws_unauthorized_error() -> None:
    """Test removeRelay endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "credit.remove_relay.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_relay(
            relay_token="relay_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/credit/relay/remove", None, 1)


def test_credit_remove_relay_throws_too_many_requests_error() -> None:
    """Test removeRelay endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "credit.remove_relay.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_relay(
            relay_token="relay_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/credit/relay/remove", None, 1)


def test_credit_remove_relay_throws_internal_server_error() -> None:
    """Test removeRelay endpoint error response (InternalServerError) with WireMock"""
    test_id = "credit.remove_relay.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_relay(
            relay_token="relay_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/remove", None, 1)


def test_credit_remove_relay_throws_client_request_error() -> None:
    """Test removeRelay endpoint error response (ClientRequestError) with WireMock"""
    test_id = "credit.remove_relay.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_relay(
            relay_token="relay_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/credit/relay/remove", None, 1)


def test_credit_remove_relay_throws_server_error() -> None:
    """Test removeRelay endpoint error response (ServerError) with WireMock"""
    test_id = "credit.remove_relay.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.credit.remove_relay(
            relay_token="relay_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/credit/relay/remove", None, 1)
