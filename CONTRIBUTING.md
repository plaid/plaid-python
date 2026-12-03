# Contributing

Instructions for contributing to [plaid-python][1]. A python client library for the [Plaid API][2]. This library is fully generated from the [Plaid OpenAPI spec][3].

## Setup

The package supports Python 3.10 and later. Install [Poetry](https://python-poetry.org/), then install the dependencies with `poetry install`.

## Running Tests

- Type-check with `poetry run mypy .`.
- Run the unit and WireMock-backed tests with `poetry run pytest -n auto .`. The wire tests start a WireMock container, so Docker must be running.
- Run the previous SDK's Sandbox tests (`plaid.legacy`) by copying your `client_id` and Sandbox `secret` from the [Plaid Dashboard](https://dashboard.plaid.com/) into `CLIENT_ID` and `SECRET`, then running `poetry run pytest tests/legacy/*_integration.py`. A plain `pytest` run doesn't collect them.

[1]: https://github.com/plaid/plaid-python
[2]: https://plaid.com
[3]: https://github.com/plaid/plaid-openapi
