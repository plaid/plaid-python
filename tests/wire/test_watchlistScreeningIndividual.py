import pytest
from .conftest import get_client, verify_request_count

from plaid.core import ApiError


def test_watchlistScreeningIndividual_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "watchlist_screening_individual.create.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.create(
        search_terms={"watchlist_program_id": "prg_2eRPsDnL66rZ7H", "legal_name": "Aleksey Potemkin"},
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/create", None, 1)


def test_watchlistScreeningIndividual_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.create.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create(
            search_terms={"watchlist_program_id": "watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/create", None, 1)


def test_watchlistScreeningIndividual_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.create.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create(
            search_terms={"watchlist_program_id": "watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/create", None, 1)


def test_watchlistScreeningIndividual_create_throws_too_many_requests_error() -> None:
    """Test create endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.create.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create(
            search_terms={"watchlist_program_id": "watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/create", None, 1)


def test_watchlistScreeningIndividual_create_throws_internal_server_error() -> None:
    """Test create endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.create.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create(
            search_terms={"watchlist_program_id": "watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/create", None, 1)


def test_watchlistScreeningIndividual_create_throws_client_request_error() -> None:
    """Test create endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.create.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create(
            search_terms={"watchlist_program_id": "watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/create", None, 1)


def test_watchlistScreeningIndividual_create_throws_server_error() -> None:
    """Test create endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.create.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create(
            search_terms={"watchlist_program_id": "watchlist_program_id", "legal_name": "legal_name"},
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/create", None, 1)


def test_watchlistScreeningIndividual_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "watchlist_screening_individual.get.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.get(
        watchlist_screening_id="scr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/get", None, 1)


def test_watchlistScreeningIndividual_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.get.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/get", None, 1)


def test_watchlistScreeningIndividual_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.get.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/get", None, 1)


def test_watchlistScreeningIndividual_get_throws_too_many_requests_error() -> None:
    """Test get endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.get.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/get", None, 1)


def test_watchlistScreeningIndividual_get_throws_internal_server_error() -> None:
    """Test get endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.get.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/get", None, 1)


def test_watchlistScreeningIndividual_get_throws_client_request_error() -> None:
    """Test get endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.get.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/get", None, 1)


def test_watchlistScreeningIndividual_get_throws_server_error() -> None:
    """Test get endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.get.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/get", None, 1)


def test_watchlistScreeningIndividual_list_history() -> None:
    """Test listHistory endpoint with WireMock"""
    test_id = "watchlist_screening_individual.list_history.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.list_history(
        watchlist_screening_id="scr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/history/list", None, 1)


def test_watchlistScreeningIndividual_list_history_throws_bad_request_error() -> None:
    """Test listHistory endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_history.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_history(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/history/list", None, 1)


def test_watchlistScreeningIndividual_list_history_throws_unauthorized_error() -> None:
    """Test listHistory endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.list_history.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_history(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/history/list", None, 1)


def test_watchlistScreeningIndividual_list_history_throws_too_many_requests_error() -> None:
    """Test listHistory endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.list_history.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_history(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/history/list", None, 1)


def test_watchlistScreeningIndividual_list_history_throws_internal_server_error() -> None:
    """Test listHistory endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_history.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_history(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/history/list", None, 1)


def test_watchlistScreeningIndividual_list_history_throws_client_request_error() -> None:
    """Test listHistory endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_history.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_history(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/history/list", None, 1)


def test_watchlistScreeningIndividual_list_history_throws_server_error() -> None:
    """Test listHistory endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_history.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_history(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/history/list", None, 1)


def test_watchlistScreeningIndividual_list_hits() -> None:
    """Test listHits endpoint with WireMock"""
    test_id = "watchlist_screening_individual.list_hits.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.list_hits(
        watchlist_screening_id="scr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/hit/list", None, 1)


def test_watchlistScreeningIndividual_list_hits_throws_bad_request_error() -> None:
    """Test listHits endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_hits.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_hits(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/hit/list", None, 1)


def test_watchlistScreeningIndividual_list_hits_throws_unauthorized_error() -> None:
    """Test listHits endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.list_hits.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_hits(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/hit/list", None, 1)


def test_watchlistScreeningIndividual_list_hits_throws_too_many_requests_error() -> None:
    """Test listHits endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.list_hits.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_hits(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/hit/list", None, 1)


def test_watchlistScreeningIndividual_list_hits_throws_internal_server_error() -> None:
    """Test listHits endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_hits.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_hits(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/hit/list", None, 1)


def test_watchlistScreeningIndividual_list_hits_throws_client_request_error() -> None:
    """Test listHits endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_hits.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_hits(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/hit/list", None, 1)


def test_watchlistScreeningIndividual_list_hits_throws_server_error() -> None:
    """Test listHits endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_hits.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_hits(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/hit/list", None, 1)


def test_watchlistScreeningIndividual_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "watchlist_screening_individual.list_.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.list(
        watchlist_program_id="prg_2eRPsDnL66rZ7H",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/list", None, 1)


def test_watchlistScreeningIndividual_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/list", None, 1)


def test_watchlistScreeningIndividual_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.list_.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/list", None, 1)


def test_watchlistScreeningIndividual_list__throws_too_many_requests_error() -> None:
    """Test list endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.list_.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/list", None, 1)


def test_watchlistScreeningIndividual_list__throws_internal_server_error() -> None:
    """Test list endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/list", None, 1)


def test_watchlistScreeningIndividual_list__throws_client_request_error() -> None:
    """Test list endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/list", None, 1)


def test_watchlistScreeningIndividual_list__throws_server_error() -> None:
    """Test list endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/list", None, 1)


def test_watchlistScreeningIndividual_get_program() -> None:
    """Test getProgram endpoint with WireMock"""
    test_id = "watchlist_screening_individual.get_program.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.get_program(
        watchlist_program_id="prg_2eRPsDnL66rZ7H",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/get", None, 1)


def test_watchlistScreeningIndividual_get_program_throws_bad_request_error() -> None:
    """Test getProgram endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.get_program.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get_program(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/get", None, 1)


def test_watchlistScreeningIndividual_get_program_throws_unauthorized_error() -> None:
    """Test getProgram endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.get_program.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get_program(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/get", None, 1)


def test_watchlistScreeningIndividual_get_program_throws_too_many_requests_error() -> None:
    """Test getProgram endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.get_program.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get_program(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/get", None, 1)


def test_watchlistScreeningIndividual_get_program_throws_internal_server_error() -> None:
    """Test getProgram endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.get_program.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get_program(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/get", None, 1)


def test_watchlistScreeningIndividual_get_program_throws_client_request_error() -> None:
    """Test getProgram endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.get_program.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get_program(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/get", None, 1)


def test_watchlistScreeningIndividual_get_program_throws_server_error() -> None:
    """Test getProgram endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.get_program.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.get_program(
            watchlist_program_id="watchlist_program_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/get", None, 1)


def test_watchlistScreeningIndividual_list_programs() -> None:
    """Test listPrograms endpoint with WireMock"""
    test_id = "watchlist_screening_individual.list_programs.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.list_programs()
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/list", None, 1)


def test_watchlistScreeningIndividual_list_programs_throws_bad_request_error() -> None:
    """Test listPrograms endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_programs.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_programs()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/list", None, 1)


def test_watchlistScreeningIndividual_list_programs_throws_unauthorized_error() -> None:
    """Test listPrograms endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.list_programs.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_programs()
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/list", None, 1)


def test_watchlistScreeningIndividual_list_programs_throws_too_many_requests_error() -> None:
    """Test listPrograms endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.list_programs.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_programs()
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/list", None, 1)


def test_watchlistScreeningIndividual_list_programs_throws_internal_server_error() -> None:
    """Test listPrograms endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_programs.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_programs()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/list", None, 1)


def test_watchlistScreeningIndividual_list_programs_throws_client_request_error() -> None:
    """Test listPrograms endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_programs.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_programs()
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/list", None, 1)


def test_watchlistScreeningIndividual_list_programs_throws_server_error() -> None:
    """Test listPrograms endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_programs.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_programs()
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/program/list", None, 1)


def test_watchlistScreeningIndividual_create_review() -> None:
    """Test createReview endpoint with WireMock"""
    test_id = "watchlist_screening_individual.create_review.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.create_review(
        confirmed_hits=["scrhit_52xR9LKo77r1Np"],
        dismissed_hits=["scrhit_52xR9LKo77r1Np"],
        watchlist_screening_id="scr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/create", None, 1)


def test_watchlistScreeningIndividual_create_review_throws_bad_request_error() -> None:
    """Test createReview endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.create_review.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/create", None, 1)


def test_watchlistScreeningIndividual_create_review_throws_unauthorized_error() -> None:
    """Test createReview endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.create_review.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/create", None, 1)


def test_watchlistScreeningIndividual_create_review_throws_too_many_requests_error() -> None:
    """Test createReview endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.create_review.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/create", None, 1)


def test_watchlistScreeningIndividual_create_review_throws_internal_server_error() -> None:
    """Test createReview endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.create_review.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/create", None, 1)


def test_watchlistScreeningIndividual_create_review_throws_client_request_error() -> None:
    """Test createReview endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.create_review.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/create", None, 1)


def test_watchlistScreeningIndividual_create_review_throws_server_error() -> None:
    """Test createReview endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.create_review.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.create_review(
            confirmed_hits=["confirmed_hits", "confirmed_hits"],
            dismissed_hits=["dismissed_hits", "dismissed_hits"],
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/create", None, 1)


def test_watchlistScreeningIndividual_list_reviews() -> None:
    """Test listReviews endpoint with WireMock"""
    test_id = "watchlist_screening_individual.list_reviews.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.list_reviews(
        watchlist_screening_id="scr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/list", None, 1)


def test_watchlistScreeningIndividual_list_reviews_throws_bad_request_error() -> None:
    """Test listReviews endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_reviews.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_reviews(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/list", None, 1)


def test_watchlistScreeningIndividual_list_reviews_throws_unauthorized_error() -> None:
    """Test listReviews endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.list_reviews.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_reviews(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/list", None, 1)


def test_watchlistScreeningIndividual_list_reviews_throws_too_many_requests_error() -> None:
    """Test listReviews endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.list_reviews.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_reviews(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/list", None, 1)


def test_watchlistScreeningIndividual_list_reviews_throws_internal_server_error() -> None:
    """Test listReviews endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_reviews.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_reviews(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/list", None, 1)


def test_watchlistScreeningIndividual_list_reviews_throws_client_request_error() -> None:
    """Test listReviews endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.list_reviews.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_reviews(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/list", None, 1)


def test_watchlistScreeningIndividual_list_reviews_throws_server_error() -> None:
    """Test listReviews endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.list_reviews.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.list_reviews(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/review/list", None, 1)


def test_watchlistScreeningIndividual_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "watchlist_screening_individual.update.0"
    client = get_client(test_id)
    client.watchlist_screening_individual.update(
        watchlist_screening_id="scr_52xR9LKo77r1Np",
    )
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/update", None, 1)


def test_watchlistScreeningIndividual_update_throws_bad_request_error() -> None:
    """Test update endpoint error response (BadRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.update.1"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.update(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/update", None, 1)


def test_watchlistScreeningIndividual_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "watchlist_screening_individual.update.2"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.update(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 401
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/update", None, 1)


def test_watchlistScreeningIndividual_update_throws_too_many_requests_error() -> None:
    """Test update endpoint error response (TooManyRequestsError) with WireMock"""
    test_id = "watchlist_screening_individual.update.3"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.update(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 429
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/update", None, 1)


def test_watchlistScreeningIndividual_update_throws_internal_server_error() -> None:
    """Test update endpoint error response (InternalServerError) with WireMock"""
    test_id = "watchlist_screening_individual.update.4"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.update(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/update", None, 1)


def test_watchlistScreeningIndividual_update_throws_client_request_error() -> None:
    """Test update endpoint error response (ClientRequestError) with WireMock"""
    test_id = "watchlist_screening_individual.update.5"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.update(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 400
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/update", None, 1)


def test_watchlistScreeningIndividual_update_throws_server_error() -> None:
    """Test update endpoint error response (ServerError) with WireMock"""
    test_id = "watchlist_screening_individual.update.6"
    client = get_client(test_id)
    with pytest.raises(ApiError) as exc_info:
        client.watchlist_screening_individual.update(
            watchlist_screening_id="watchlist_screening_id",
        )
    assert exc_info.value.status_code == 500
    verify_request_count(test_id, "POST", "/watchlist_screening/individual/update", None, 1)
