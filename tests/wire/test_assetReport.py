import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_assetReport_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "asset_report.create.0"
    client = get_client(test_id)
    client.asset_report.create(
        days_requested=1,
    )
    verify_request_count(test_id, "POST", "/asset_report/create", None, 1)


def test_assetReport_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create(
            days_requested=731,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/create", None, 1)


def test_assetReport_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create(
            days_requested=731,
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/create", None, 1)


def test_assetReport_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create(
            days_requested=731,
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/create", None, 1)


def test_assetReport_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create(
            days_requested=731,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/create", None, 1)


def test_assetReport_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create(
            days_requested=731,
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/create", None, 1)


def test_assetReport_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create(
            days_requested=731,
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/create", None, 1)


def test_assetReport_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "asset_report.get.0"
    client = get_client(test_id)
    client.asset_report.get()
    verify_request_count(test_id, "POST", "/asset_report/get", None, 1)


def test_assetReport_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/get", None, 1)


def test_assetReport_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/get", None, 1)


def test_assetReport_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/get", None, 1)


def test_assetReport_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/get", None, 1)


def test_assetReport_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/get", None, 1)


def test_assetReport_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/get", None, 1)


def test_assetReport_get_pdf() -> None:
    """Test getPdf endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.get_pdf.0"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_pdf(
            asset_report_token="asset_report_token",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/pdf/get", None, 1)


def test_assetReport_get_pdf_throws_unauthorized_error() -> None:
    """Test getPdf endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.get_pdf.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_pdf(
            asset_report_token="asset_report_token",
        ):
            pass
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/pdf/get", None, 1)


def test_assetReport_get_pdf_throws_too_many_requests_error() -> None:
    """Test getPdf endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.get_pdf.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_pdf(
            asset_report_token="asset_report_token",
        ):
            pass
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/pdf/get", None, 1)


def test_assetReport_get_pdf_throws_internal_server_error() -> None:
    """Test getPdf endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.get_pdf.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_pdf(
            asset_report_token="asset_report_token",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/pdf/get", None, 1)


def test_assetReport_get_pdf_throws_client_request_error() -> None:
    """Test getPdf endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.get_pdf.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_pdf(
            asset_report_token="asset_report_token",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/pdf/get", None, 1)


def test_assetReport_get_pdf_throws_server_error() -> None:
    """Test getPdf endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.get_pdf.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_pdf(
            asset_report_token="asset_report_token",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/pdf/get", None, 1)


def test_assetReport_refresh() -> None:
    """Test refresh endpoint with WireMock"""
    test_id = "asset_report.refresh.0"
    client = get_client(test_id)
    client.asset_report.refresh(
        asset_report_token="asset_report_token",
    )
    verify_request_count(test_id, "POST", "/asset_report/refresh", None, 1)


def test_assetReport_refresh_throws_bad_request_error() -> None:
    """Test refresh endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.refresh.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.refresh(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/refresh", None, 1)


def test_assetReport_refresh_throws_unauthorized_error() -> None:
    """Test refresh endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.refresh.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.refresh(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/refresh", None, 1)


def test_assetReport_refresh_throws_too_many_requests_error() -> None:
    """Test refresh endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.refresh.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.refresh(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/refresh", None, 1)


def test_assetReport_refresh_throws_internal_server_error() -> None:
    """Test refresh endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.refresh.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.refresh(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/refresh", None, 1)


def test_assetReport_refresh_throws_client_request_error() -> None:
    """Test refresh endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.refresh.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.refresh(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/refresh", None, 1)


def test_assetReport_refresh_throws_server_error() -> None:
    """Test refresh endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.refresh.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.refresh(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/refresh", None, 1)


def test_assetReport_filter() -> None:
    """Test filter endpoint with WireMock"""
    test_id = "asset_report.filter.0"
    client = get_client(test_id)
    client.asset_report.filter(
        asset_report_token="asset_report_token",
        account_ids_to_exclude=["account_ids_to_exclude"],
    )
    verify_request_count(test_id, "POST", "/asset_report/filter", None, 1)


def test_assetReport_filter_throws_bad_request_error() -> None:
    """Test filter endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.filter.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.filter(
            asset_report_token="asset_report_token",
            account_ids_to_exclude=["account_ids_to_exclude", "account_ids_to_exclude"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/filter", None, 1)


def test_assetReport_filter_throws_unauthorized_error() -> None:
    """Test filter endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.filter.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.filter(
            asset_report_token="asset_report_token",
            account_ids_to_exclude=["account_ids_to_exclude", "account_ids_to_exclude"],
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/filter", None, 1)


def test_assetReport_filter_throws_too_many_requests_error() -> None:
    """Test filter endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.filter.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.filter(
            asset_report_token="asset_report_token",
            account_ids_to_exclude=["account_ids_to_exclude", "account_ids_to_exclude"],
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/filter", None, 1)


def test_assetReport_filter_throws_internal_server_error() -> None:
    """Test filter endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.filter.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.filter(
            asset_report_token="asset_report_token",
            account_ids_to_exclude=["account_ids_to_exclude", "account_ids_to_exclude"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/filter", None, 1)


def test_assetReport_filter_throws_client_request_error() -> None:
    """Test filter endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.filter.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.filter(
            asset_report_token="asset_report_token",
            account_ids_to_exclude=["account_ids_to_exclude", "account_ids_to_exclude"],
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/filter", None, 1)


def test_assetReport_filter_throws_server_error() -> None:
    """Test filter endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.filter.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.filter(
            asset_report_token="asset_report_token",
            account_ids_to_exclude=["account_ids_to_exclude", "account_ids_to_exclude"],
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/filter", None, 1)


def test_assetReport_remove() -> None:
    """Test remove endpoint with WireMock"""
    test_id = "asset_report.remove.0"
    client = get_client(test_id)
    client.asset_report.remove(
        asset_report_token="asset_report_token",
    )
    verify_request_count(test_id, "POST", "/asset_report/remove", None, 1)


def test_assetReport_remove_throws_bad_request_error() -> None:
    """Test remove endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.remove.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/remove", None, 1)


def test_assetReport_remove_throws_unauthorized_error() -> None:
    """Test remove endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.remove.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/remove", None, 1)


def test_assetReport_remove_throws_too_many_requests_error() -> None:
    """Test remove endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.remove.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/remove", None, 1)


def test_assetReport_remove_throws_internal_server_error() -> None:
    """Test remove endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.remove.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/remove", None, 1)


def test_assetReport_remove_throws_client_request_error() -> None:
    """Test remove endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.remove.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/remove", None, 1)


def test_assetReport_remove_throws_server_error() -> None:
    """Test remove endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.remove.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/remove", None, 1)


def test_assetReport_create_audit_copy() -> None:
    """Test createAuditCopy endpoint with WireMock"""
    test_id = "asset_report.create_audit_copy.0"
    client = get_client(test_id)
    client.asset_report.create_audit_copy(
        asset_report_token="asset_report_token",
    )
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/create", None, 1)


def test_assetReport_create_audit_copy_throws_bad_request_error() -> None:
    """Test createAuditCopy endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.create_audit_copy.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create_audit_copy(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/create", None, 1)


def test_assetReport_create_audit_copy_throws_unauthorized_error() -> None:
    """Test createAuditCopy endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.create_audit_copy.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create_audit_copy(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/create", None, 1)


def test_assetReport_create_audit_copy_throws_too_many_requests_error() -> None:
    """Test createAuditCopy endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.create_audit_copy.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create_audit_copy(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/create", None, 1)


def test_assetReport_create_audit_copy_throws_internal_server_error() -> None:
    """Test createAuditCopy endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.create_audit_copy.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create_audit_copy(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/create", None, 1)


def test_assetReport_create_audit_copy_throws_client_request_error() -> None:
    """Test createAuditCopy endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.create_audit_copy.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create_audit_copy(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/create", None, 1)


def test_assetReport_create_audit_copy_throws_server_error() -> None:
    """Test createAuditCopy endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.create_audit_copy.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.create_audit_copy(
            asset_report_token="asset_report_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/create", None, 1)


def test_assetReport_get_audit_copy() -> None:
    """Test getAuditCopy endpoint with WireMock"""
    test_id = "asset_report.get_audit_copy.0"
    client = get_client(test_id)
    client.asset_report.get_audit_copy(
        audit_copy_token="audit_copy_token",
    )
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/get", None, 1)


def test_assetReport_get_audit_copy_throws_bad_request_error() -> None:
    """Test getAuditCopy endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.get_audit_copy.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/get", None, 1)


def test_assetReport_get_audit_copy_throws_unauthorized_error() -> None:
    """Test getAuditCopy endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.get_audit_copy.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/get", None, 1)


def test_assetReport_get_audit_copy_throws_too_many_requests_error() -> None:
    """Test getAuditCopy endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.get_audit_copy.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/get", None, 1)


def test_assetReport_get_audit_copy_throws_internal_server_error() -> None:
    """Test getAuditCopy endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.get_audit_copy.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/get", None, 1)


def test_assetReport_get_audit_copy_throws_client_request_error() -> None:
    """Test getAuditCopy endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.get_audit_copy.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/get", None, 1)


def test_assetReport_get_audit_copy_throws_server_error() -> None:
    """Test getAuditCopy endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.get_audit_copy.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.get_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/get", None, 1)


def test_assetReport_get_audit_copy_pdf() -> None:
    """Test getAuditCopyPdf endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.get_audit_copy_pdf.0"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_audit_copy_pdf(
            audit_copy_token="audit_copy_token",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/pdf/get", None, 1)


def test_assetReport_get_audit_copy_pdf_throws_unauthorized_error() -> None:
    """Test getAuditCopyPdf endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.get_audit_copy_pdf.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_audit_copy_pdf(
            audit_copy_token="audit_copy_token",
        ):
            pass
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/pdf/get", None, 1)


def test_assetReport_get_audit_copy_pdf_throws_too_many_requests_error() -> None:
    """Test getAuditCopyPdf endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.get_audit_copy_pdf.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_audit_copy_pdf(
            audit_copy_token="audit_copy_token",
        ):
            pass
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/pdf/get", None, 1)


def test_assetReport_get_audit_copy_pdf_throws_internal_server_error() -> None:
    """Test getAuditCopyPdf endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.get_audit_copy_pdf.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_audit_copy_pdf(
            audit_copy_token="audit_copy_token",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/pdf/get", None, 1)


def test_assetReport_get_audit_copy_pdf_throws_client_request_error() -> None:
    """Test getAuditCopyPdf endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.get_audit_copy_pdf.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_audit_copy_pdf(
            audit_copy_token="audit_copy_token",
        ):
            pass
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/pdf/get", None, 1)


def test_assetReport_get_audit_copy_pdf_throws_server_error() -> None:
    """Test getAuditCopyPdf endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.get_audit_copy_pdf.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        for _ in client.asset_report.get_audit_copy_pdf(
            audit_copy_token="audit_copy_token",
        ):
            pass
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/pdf/get", None, 1)


def test_assetReport_remove_audit_copy() -> None:
    """Test removeAuditCopy endpoint with WireMock"""
    test_id = "asset_report.remove_audit_copy.0"
    client = get_client(test_id)
    client.asset_report.remove_audit_copy(
        audit_copy_token="audit_copy_token",
    )
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/remove", None, 1)


def test_assetReport_remove_audit_copy_throws_bad_request_error() -> None:
    """Test removeAuditCopy endpoint error response (BadRequestError) with WireMock"""
    test_id = "asset_report.remove_audit_copy.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/remove", None, 1)


def test_assetReport_remove_audit_copy_throws_unauthorized_error() -> None:
    """Test removeAuditCopy endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "asset_report.remove_audit_copy.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/remove", None, 1)


def test_assetReport_remove_audit_copy_throws_too_many_requests_error() -> None:
    """Test removeAuditCopy endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "asset_report.remove_audit_copy.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/remove", None, 1)


def test_assetReport_remove_audit_copy_throws_internal_server_error() -> None:
    """Test removeAuditCopy endpoint error response (InternalServerError) with WireMock"""
    test_id = "asset_report.remove_audit_copy.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/remove", None, 1)


def test_assetReport_remove_audit_copy_throws_client_request_error() -> None:
    """Test removeAuditCopy endpoint error response (ClientRequestError) with WireMock"""
    test_id = "asset_report.remove_audit_copy.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/remove", None, 1)


def test_assetReport_remove_audit_copy_throws_server_error() -> None:
    """Test removeAuditCopy endpoint error response (ServerError) with WireMock"""
    test_id = "asset_report.remove_audit_copy.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.asset_report.remove_audit_copy(
            audit_copy_token="audit_copy_token",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/asset_report/audit_copy/remove", None, 1)
