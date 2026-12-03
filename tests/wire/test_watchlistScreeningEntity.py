import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_watchlistScreeningEntity_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "watchlist_screening_entity.create.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.create(
        search_terms={"entity_watchlist_program_id": "entprg_2eRPsDnL66rZ7H", "legal_name": "Al-Qaida"},
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/create", None, 1)


def test_watchlistScreeningEntity_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create(
            search_terms={"entity_watchlist_program_id": "entity_watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/create", None, 1)


def test_watchlistScreeningEntity_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create(
            search_terms={"entity_watchlist_program_id": "entity_watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/create", None, 1)


def test_watchlistScreeningEntity_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create(
            search_terms={"entity_watchlist_program_id": "entity_watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/create", None, 1)


def test_watchlistScreeningEntity_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create(
            search_terms={"entity_watchlist_program_id": "entity_watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/create", None, 1)


def test_watchlistScreeningEntity_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create(
            search_terms={"entity_watchlist_program_id": "entity_watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/create", None, 1)


def test_watchlistScreeningEntity_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create(
            search_terms={"entity_watchlist_program_id": "entity_watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/create", None, 1)


def test_watchlistScreeningEntity_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "watchlist_screening_entity.get.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.get(
        entity_watchlist_screening_id="entscr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/get", None, 1)


def test_watchlistScreeningEntity_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/get", None, 1)


def test_watchlistScreeningEntity_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/get", None, 1)


def test_watchlistScreeningEntity_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/get", None, 1)


def test_watchlistScreeningEntity_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/get", None, 1)


def test_watchlistScreeningEntity_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/get", None, 1)


def test_watchlistScreeningEntity_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/get", None, 1)


def test_watchlistScreeningEntity_list_history() -> None:
    """Test listHistory endpoint with WireMock"""
    test_id = "watchlist_screening_entity.list_history.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.list_history(
        entity_watchlist_screening_id="entscr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/history/list", None, 1)


def test_watchlistScreeningEntity_list_history_throws_bad_request_error() -> None:
    """Test listHistory endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_history.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_history(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/history/list", None, 1)


def test_watchlistScreeningEntity_list_history_throws_unauthorized_error() -> None:
    """Test listHistory endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.list_history.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_history(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/history/list", None, 1)


def test_watchlistScreeningEntity_list_history_throws_too_many_requests_error() -> None:
    """Test listHistory endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.list_history.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_history(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/history/list", None, 1)


def test_watchlistScreeningEntity_list_history_throws_internal_server_error() -> None:
    """Test listHistory endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_history.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_history(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/history/list", None, 1)


def test_watchlistScreeningEntity_list_history_throws_client_request_error() -> None:
    """Test listHistory endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_history.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_history(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/history/list", None, 1)


def test_watchlistScreeningEntity_list_history_throws_server_error() -> None:
    """Test listHistory endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_history.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_history(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/history/list", None, 1)


def test_watchlistScreeningEntity_list_hits() -> None:
    """Test listHits endpoint with WireMock"""
    test_id = "watchlist_screening_entity.list_hits.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.list_hits(
        entity_watchlist_screening_id="entscr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/hit/list", None, 1)


def test_watchlistScreeningEntity_list_hits_throws_bad_request_error() -> None:
    """Test listHits endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_hits.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_hits(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/hit/list", None, 1)


def test_watchlistScreeningEntity_list_hits_throws_unauthorized_error() -> None:
    """Test listHits endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.list_hits.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_hits(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/hit/list", None, 1)


def test_watchlistScreeningEntity_list_hits_throws_too_many_requests_error() -> None:
    """Test listHits endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.list_hits.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_hits(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/hit/list", None, 1)


def test_watchlistScreeningEntity_list_hits_throws_internal_server_error() -> None:
    """Test listHits endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_hits.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_hits(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/hit/list", None, 1)


def test_watchlistScreeningEntity_list_hits_throws_client_request_error() -> None:
    """Test listHits endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_hits.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_hits(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/hit/list", None, 1)


def test_watchlistScreeningEntity_list_hits_throws_server_error() -> None:
    """Test listHits endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_hits.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_hits(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/hit/list", None, 1)


def test_watchlistScreeningEntity_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "watchlist_screening_entity.list_.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.list(
        entity_watchlist_program_id="entprg_2eRPsDnL66rZ7H",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/list", None, 1)


def test_watchlistScreeningEntity_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/list", None, 1)


def test_watchlistScreeningEntity_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/list", None, 1)


def test_watchlistScreeningEntity_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/list", None, 1)


def test_watchlistScreeningEntity_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/list", None, 1)


def test_watchlistScreeningEntity_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/list", None, 1)


def test_watchlistScreeningEntity_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/list", None, 1)


def test_watchlistScreeningEntity_get_program() -> None:
    """Test getProgram endpoint with WireMock"""
    test_id = "watchlist_screening_entity.get_program.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.get_program(
        entity_watchlist_program_id="entprg_2eRPsDnL66rZ7H",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/get", None, 1)


def test_watchlistScreeningEntity_get_program_throws_bad_request_error() -> None:
    """Test getProgram endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.get_program.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get_program(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/get", None, 1)


def test_watchlistScreeningEntity_get_program_throws_unauthorized_error() -> None:
    """Test getProgram endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.get_program.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get_program(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/get", None, 1)


def test_watchlistScreeningEntity_get_program_throws_too_many_requests_error() -> None:
    """Test getProgram endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.get_program.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get_program(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/get", None, 1)


def test_watchlistScreeningEntity_get_program_throws_internal_server_error() -> None:
    """Test getProgram endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.get_program.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get_program(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/get", None, 1)


def test_watchlistScreeningEntity_get_program_throws_client_request_error() -> None:
    """Test getProgram endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.get_program.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get_program(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/get", None, 1)


def test_watchlistScreeningEntity_get_program_throws_server_error() -> None:
    """Test getProgram endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.get_program.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.get_program(
            entity_watchlist_program_id="entity_watchlist_program_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/get", None, 1)


def test_watchlistScreeningEntity_list_programs() -> None:
    """Test listPrograms endpoint with WireMock"""
    test_id = "watchlist_screening_entity.list_programs.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.list_programs()
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/list", None, 1)


def test_watchlistScreeningEntity_list_programs_throws_bad_request_error() -> None:
    """Test listPrograms endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_programs.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_programs()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/list", None, 1)


def test_watchlistScreeningEntity_list_programs_throws_unauthorized_error() -> None:
    """Test listPrograms endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.list_programs.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_programs()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/list", None, 1)


def test_watchlistScreeningEntity_list_programs_throws_too_many_requests_error() -> None:
    """Test listPrograms endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.list_programs.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_programs()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/list", None, 1)


def test_watchlistScreeningEntity_list_programs_throws_internal_server_error() -> None:
    """Test listPrograms endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_programs.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_programs()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/list", None, 1)


def test_watchlistScreeningEntity_list_programs_throws_client_request_error() -> None:
    """Test listPrograms endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_programs.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_programs()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/list", None, 1)


def test_watchlistScreeningEntity_list_programs_throws_server_error() -> None:
    """Test listPrograms endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_programs.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_programs()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/program/list", None, 1)


def test_watchlistScreeningEntity_create_review() -> None:
    """Test createReview endpoint with WireMock"""
    test_id = "watchlist_screening_entity.create_review.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.create_review(
        confirmed_hits=["enthit_52xR9LKo77r1Np"],
        dismissed_hits=["enthit_52xR9LKo77r1Np"],
        entity_watchlist_screening_id="entscr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/create", None, 1)


def test_watchlistScreeningEntity_create_review_throws_bad_request_error() -> None:
    """Test createReview endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.create_review.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/create", None, 1)


def test_watchlistScreeningEntity_create_review_throws_unauthorized_error() -> None:
    """Test createReview endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.create_review.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/create", None, 1)


def test_watchlistScreeningEntity_create_review_throws_too_many_requests_error() -> None:
    """Test createReview endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.create_review.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/create", None, 1)


def test_watchlistScreeningEntity_create_review_throws_internal_server_error() -> None:
    """Test createReview endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.create_review.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/create", None, 1)


def test_watchlistScreeningEntity_create_review_throws_client_request_error() -> None:
    """Test createReview endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.create_review.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/create", None, 1)


def test_watchlistScreeningEntity_create_review_throws_server_error() -> None:
    """Test createReview endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.create_review.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/create", None, 1)


def test_watchlistScreeningEntity_list_reviews() -> None:
    """Test listReviews endpoint with WireMock"""
    test_id = "watchlist_screening_entity.list_reviews.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.list_reviews(
        entity_watchlist_screening_id="entscr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/list", None, 1)


def test_watchlistScreeningEntity_list_reviews_throws_bad_request_error() -> None:
    """Test listReviews endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_reviews.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_reviews(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/list", None, 1)


def test_watchlistScreeningEntity_list_reviews_throws_unauthorized_error() -> None:
    """Test listReviews endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.list_reviews.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_reviews(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/list", None, 1)


def test_watchlistScreeningEntity_list_reviews_throws_too_many_requests_error() -> None:
    """Test listReviews endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.list_reviews.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_reviews(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/list", None, 1)


def test_watchlistScreeningEntity_list_reviews_throws_internal_server_error() -> None:
    """Test listReviews endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_reviews.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_reviews(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/list", None, 1)


def test_watchlistScreeningEntity_list_reviews_throws_client_request_error() -> None:
    """Test listReviews endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.list_reviews.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_reviews(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/list", None, 1)


def test_watchlistScreeningEntity_list_reviews_throws_server_error() -> None:
    """Test listReviews endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.list_reviews.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.list_reviews(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/review/list", None, 1)


def test_watchlistScreeningEntity_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "watchlist_screening_entity.update.0"
    client = get_client(test_id)
    client.watchlist_screening_entity.update(
        entity_watchlist_screening_id="entscr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/update", None, 1)


def test_watchlistScreeningEntity_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.update.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.update(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/update", None, 1)


def test_watchlistScreeningEntity_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_entity.update.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.update(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/update", None, 1)


def test_watchlistScreeningEntity_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_entity.update.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.update(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/update", None, 1)


def test_watchlistScreeningEntity_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_entity.update.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.update(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/update", None, 1)


def test_watchlistScreeningEntity_update_throws_client_request_error() -> None:
    """Test update endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_entity.update.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.update(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/update", None, 1)


def test_watchlistScreeningEntity_update_throws_server_error() -> None:
    """Test update endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_entity.update.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_entity.update(
            entity_watchlist_screening_id="entity_watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/entity/update", None, 1)
