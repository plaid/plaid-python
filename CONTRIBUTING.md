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

## Reviewing a generated SDK candidate

Run **Review a generated Python SDK candidate** from `master` with the source workflow run ID to verify its signed package and source patch. The default dispatch only verifies. Check the proposed version and breaking changes, exported types, and changelog before approving a breaking candidate.

Maintainers can opt into candidate PR creation with `SDK_OPEN_CANDIDATES=true`. Configure the `sdk-candidate-pr` environment for `master` with the creator App's `SDK_CANDIDATE_APP_CLIENT_ID`, `SDK_CANDIDATE_APP_SLUG`, and environment-only secret `SDK_CANDIDATE_APP_PRIVATE_KEY`. Non-breaking candidates open ready for auto-merge when `SDK_AUTOMERGE_ENABLED=true` (using the separate `plaid-go-sdk-merge` App in `sdk-candidate-merge` with a PR-only bypass ruleset); breaking or major candidates always stay as drafts.

After merge, the tag workflow verifies the source patch, CI, approval (or verified non-breaking auto-merge), and exact merged commit before pushing a signed tag that starts the existing PyPI publishing workflow. Keep all private keys as environment-only secrets (never repository secrets); the caller passes them explicitly by name only because GitHub Actions requires named passthrough across reusable workflows. See the [signing controls](https://github.com/plaid/plaid-openapi/blob/2dc7e00c79faa1745d94e8093ebb41a35a351ef1/pipeline/candidates/tag/README.md) for details.
