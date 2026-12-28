# Python SDK Migration Guide

Learn how to migrate to version 48 of the Plaid Python SDK, or continue using the previous SDK.

## Overview

Version 48 of the `plaid-python` package introduces a new SDK. Plaid can release updates to the new SDK more frequently, so new API features will be available in the SDK sooner after they launch.

Version 48 also includes the previous SDK as `plaid.legacy`, and each version 48 release updates it with the same API changes as the new SDK. Plaid has not set a date to remove `plaid.legacy`, so you can migrate at your own pace.

### Summary of updates

- Endpoints are grouped by product, such as `client.accounts.get` and `client.link.create_token`, instead of being methods on a single client.
- Calls take keyword arguments instead of a request model, and nested requests can use dictionaries.
- The client is configured with constructor arguments instead of a `plaid.Configuration` object.
- An async client, `AsyncPlaid`, is available alongside `Plaid`.
- Many paginated endpoints return a pager, so you do not need to write your own pagination loop.
- Errors are raised as subclasses of `ApiError` by HTTP status, and include the parsed Plaid error.
- Downloads return an iterator of bytes instead of a file.
- The new SDK uses `httpx` and `pydantic` instead of `urllib3`.

## Migration walkthrough

You can upgrade to version 48 without changing any calls, then migrate to the new SDK one workflow at a time.

## Install version 48

Update the `plaid-python` requirement in your project, for example in `requirements.txt`, then reinstall:

```
plaid-python>=48,<49
```

> [!NOTE]
> Version 48 supports Python 3.10 and later. It requires `pydantic` 1.9.2 or later (2.7.1 or later on pydantic v2) and `httpx` 0.21.2 or later.

## Switch your imports to the legacy package

Both SDKs ship in the `plaid-python` package, under the same top-level `plaid` package:

| SDK          | Import                  | Client                                 |
| ------------ | ----------------------- | -------------------------------------- |
| New SDK      | `from plaid import Plaid` | `Plaid` or `AsyncPlaid`              |
| Previous SDK | `import plaid.legacy`   | `plaid.legacy.api.plaid_api.PlaidApi`  |

To keep existing code working, change every import of `plaid` to import from `plaid.legacy` instead:

| Previous import                                          | Legacy import                                                   |
| -------------------------------------------------------- | --------------------------------------------------------------- |
| `import plaid`                                           | `import plaid.legacy as plaid`                                  |
| `from plaid import ApiException`                         | `from plaid.legacy import ApiException`                         |
| `from plaid.api import plaid_api`                        | `from plaid.legacy.api import plaid_api`                        |
| `from plaid.model.accounts_get_request import AccountsGetRequest` | `from plaid.legacy.model.accounts_get_request import AccountsGetRequest` |

Importing `plaid.legacy as plaid` keeps references such as `plaid.Configuration`, `plaid.ApiClient`, `plaid.Environment.Sandbox`, and `plaid.ApiException` working without other changes:

```python
import plaid.legacy as plaid
from plaid.legacy.api import plaid_api

configuration = plaid.Configuration(
    host=plaid.Environment.Sandbox,
    api_key={
        "clientId": client_id,
        "secret": secret,
    },
)
client = plaid_api.PlaidApi(plaid.ApiClient(configuration))
```

To make these changes across a project, you can run this command from its root and review the result:

```bash
git ls-files -z '*.py' | xargs -0 perl -pi -e 's/^(\s*)from plaid(?=[. ])/$1from plaid.legacy/; s/^(\s*)import plaid(\s*(#.*)?)$/$1import plaid.legacy as plaid$2/'
```

The command changes only lines that start with `import plaid` or `from plaid`. Update any other references by hand, such as `import plaid.model.products`, imports inside functions on the same line as other code, or `mock.patch("plaid.…")` targets in tests.

`import plaid` doesn't load the previous SDK, and both SDKs can be used side by side in one process while you migrate.

## Create a client with the new SDK

**Previous SDK**

```python
import plaid
from plaid.api import plaid_api

configuration = plaid.Configuration(
    host=plaid.Environment.Sandbox,
    api_key={
        "clientId": os.environ["PLAID_CLIENT_ID"],
        "secret": os.environ["PLAID_SECRET"],
        "plaidVersion": "2020-09-14",
    },
)
client = plaid_api.PlaidApi(plaid.ApiClient(configuration))
```

**New SDK**

```python
import os

from plaid import Plaid, PlaidEnvironment

client = Plaid(
    environment=PlaidEnvironment.SANDBOX,
    client_id=os.environ["PLAID_CLIENT_ID"],
    secret=os.environ["PLAID_SECRET"],
    version="2020-09-14",
)
```

Use `PlaidEnvironment.PRODUCTION` for Production. To send requests to another URL, such as a proxy, pass `base_url` instead of `environment`. The client reads `PLAID_CLIENT_ID`, `PLAID_SECRET`, and `PLAID_VERSION` from the environment when their arguments are omitted, and the API version defaults to `2020-09-14`. Creating a client without a secret, either as an argument or in `PLAID_SECRET`, raises an error.

> [!WARNING]
> Always set `environment` explicitly. A client created without `environment` or `base_url` sends requests to Production.

For asynchronous code, use `AsyncPlaid`, which takes the same arguments and has the same methods as coroutines:

```python
from plaid import AsyncPlaid, PlaidEnvironment

client = AsyncPlaid(environment=PlaidEnvironment.SANDBOX)
response = await client.accounts.get(access_token=access_token)
```

### Retries

The new SDK does not retry failed requests by default. The previous SDK retried requests that failed to connect up to 3 times, which is `urllib3`'s default, but did not retry HTTP errors. To retry requests that fail with HTTP 408, 409, 429, or any 5xx status, set `max_retries` on the client, or pass `request_options={"max_retries": 2}` on one call. `max_retries` counts retries after the first attempt. It also retries requests that fail to connect, except with the optional aiohttp transport, which reports a refused connection as a timeout. The SDK does not retry timeouts, or a connection that closes before a response arrives.

Before enabling retries for operations that move money, such as `/transfer/create` or `/payment_initiation/payment/create`, make sure a repeated request is safe. A request that failed with a 5xx error may already have succeeded.

### Timeouts and HTTP customization

Like the previous SDK, the new SDK sets no request timeout by default. Set one in seconds with the constructor's `timeout` argument, or pass `request_options={"timeout": 30}` on one call.

The previous SDK's `Configuration` settings for proxies, certificates, connection pools, and logging do not apply to the new SDK, which uses `httpx`. To set them, create an `httpx.Client`, or an `httpx.AsyncClient` for `AsyncPlaid`, and pass it as `httpx_client`. Unless you also pass `timeout`, requests use that client's own timeout, and `httpx` defaults to 5 seconds, so set `timeout=None` on it to keep the previous SDK's behavior:

```python
import httpx

client = Plaid(
    environment=PlaidEnvironment.SANDBOX,
    httpx_client=httpx.Client(proxy="http://proxy.example.com:8080", timeout=None),
)
```

The `proxy` argument requires `httpx` 0.26 or later. On earlier versions, use `proxies` instead.

To send additional headers on one request, pass `request_options={"additional_headers": {...}}`. To send them on every request, pass `headers` to the constructor.

The client has no `close()` method and isn't a context manager. When the `aiohttp` extra (`plaid-python[aiohttp]`) is installed, `AsyncPlaid` uses an aiohttp-based client by default, and Python prints "Unclosed client session" warnings when the program exits. To control when connections close and avoid those warnings, pass your own `httpx` client as `httpx_client` and close it yourself, for example with `async with httpx.AsyncClient(timeout=None) as http:` for `AsyncPlaid`.

## Migrate calls one endpoint at a time

Replace each call to the previous SDK with the equivalent call to the new SDK. The following table summarizes the differences:

| Area                 | Previous SDK                               | New SDK                                                   |
| -------------------- | ------------------------------------------ | --------------------------------------------------------- |
| Client               | `PlaidApi` with `plaid.Configuration`      | `Plaid` or `AsyncPlaid` with constructor arguments        |
| Calls                | `client.accounts_get(request)`             | `client.accounts.get(access_token=token)`                 |
| Requests             | Request model                              | Keyword arguments, with nested dictionaries               |
| Responses            | Generated model                            | `pydantic` model; paginated methods return a pager        |
| Reading fields       | `response["field"]` or `response.field`    | `response.field`                                          |
| Exporting models     | `to_dict()`                                | `dict()`, or `json()` for a JSON string                   |
| Errors               | `plaid.ApiException`                       | `ApiError` and subclasses                                 |
| Downloads            | File                                       | Iterator of `bytes`                                       |
| Pagination           | Your own loop                              | Pager on supported endpoints                              |
| Status and headers   | `_return_http_data_only=False`             | `with_raw_response`                                       |
| Retries              | Up to 3 for connection failures            | None unless you set `max_retries`                         |
| Field names          | `snake_case`                               | `snake_case`, with some model and method-name changes     |

**Previous SDK**

```python
from plaid.model.accounts_get_request import AccountsGetRequest

response = client.accounts_get(AccountsGetRequest(access_token=access_token))
for account in response["accounts"]:
    print(account["account_id"])
```

**New SDK**

```python
response = client.accounts.get(access_token=access_token)
for account in response.accounts:
    print(account.account_id)
```

Nested requests can use dictionaries. Every argument is keyword-only:

```python
response = client.link.create_token(
    client_name="My App",
    language="en",
    country_codes=["US"],
    products=["transactions"],
    user={"client_user_id": user_id},
)
link_token = response.link_token
```

### Getting an access token

Exchange the public token returned by Link before calling Item APIs:

```python
response = client.item.exchange_public_token(public_token=public_token)
access_token = response.access_token
```

### Method names

Method names usually follow the endpoint's path, but not always: `/link/token/create` is `client.link.create_token`, and `/item/activity/list` is `client.item.list_activity`. The SDK's `reference.md` lists every method by product with its arguments and return type, and each method's docstring describes the endpoint it calls.

Field names generally remain `snake_case`, but model names and acronym casing can change. Request and response types are importable from `plaid`, such as `from plaid import AccountsGetResponse`. Endpoint methods take keyword arguments, so renaming a request model does not update the call.

### Enums

Enums are strings, such as `"transactions"`, rather than model classes such as `Products("transactions")`. Their types, such as `Products`, list the known values for type checkers. Plaid can add enum values, so handle values you have not seen before instead of raising.

### Default values

The previous SDK's request models filled in some required fields that you did not set: `days_requested` (`365`) on `CashflowReportRefreshRequest`, `gave_consent` (`False`) on `IdentityVerificationCreateRequest`, and `product` on each Plaid Check product configuration. The new SDK sends only the arguments you pass, so pass these values yourself.

### Nullable fields

For nullable request fields, omitting an argument and passing `None` send different requests:

```python
# Omits identity.
client.user.update(user_id=user_id)

# Sends identity: null.
client.user.update(user_id=user_id, identity=None)
```

Pass only the arguments you mean to send. In particular, `client.transactions.sync(access_token=access_token, cursor=None)` sends `"cursor": null`; to start from the beginning, omit `cursor` or pass an empty string.

Required-field and type checks that the previous SDK made when building a request model are now made by the API, or by a type checker such as mypy. If an input must be rejected before a request is sent, validate it in your application.

mypy doesn't check calls made through the product properties, such as `client.item.exchange_public_token(...)`, because it reads those properties as `Any`. Pyright and Pylance do check them.

### Reading and exporting models

Responses are `pydantic` models. Read fields as attributes; dictionary-style access such as `response["accounts"]` no longer works.

To get a dictionary or a JSON string, replace `to_dict()` with:

```python
data = response.dict()
json_string = response.json()
```

`json()` keeps dates and timestamps as ISO 8601 strings, so you no longer need `json.dumps(..., default=str)`. `dict()` keeps them as `date` and `datetime` objects.

The new SDK doesn't reject a response that has fields or values it doesn't know about. Unknown fields are kept on the model and in exports. A union value whose type the SDK doesn't recognize, such as a new product in `/cra/servicing/subscription/get`, is returned as a `dict` rather than a model.

### Numbers

Number fields hold the value as the API sent it. A whole-number amount such as `12` can be an `int` rather than a `float`. If you need decimal arithmetic, convert values yourself; converting an already-rounded `float` to `Decimal` cannot recover lost digits.

### Dates and timestamps

As in the previous SDK, date fields are `datetime.date` objects and timestamp fields are timezone-aware `datetime.datetime` objects in responses. Requests accept `date` and `datetime` objects or ISO 8601 strings.

Pass timezone-aware `datetime` values. A naive `datetime` is sent with the UTC offset your machine has today, which is wrong for dates on the other side of a daylight saving time change.

### Status codes and headers

Calls return only the response model. To read the HTTP status code and headers, call the method through `with_raw_response` on its product. The model is in `data`:

```python
raw = client.accounts.with_raw_response.get(access_token=access_token)
status = raw.status_code
request_id = raw.data.request_id
```

Most responses include `request_id` in the body. Errors carry their status and headers, as described in [Update error handling](#update-error-handling).

### Downloads

Downloads return an iterator of `bytes` instead of a file:

```python
with open("asset-report.pdf", "wb") as f:
    for chunk in client.asset_report.get_pdf(asset_report_token=asset_report_token):
        f.write(chunk)
```

To set the size of each chunk, pass `request_options={"chunk_size": 65536}`.

Methods that download a file, such as `asset_report.get_pdf`, return an async iterator on `AsyncPlaid`: read them with `async for chunk in client.asset_report.get_pdf(...)`, not `await`.

### Uploads

Uploads take a file opened in binary mode, `bytes`, or a `(filename, content, content_type)` tuple. For `/transfer/diligence/document/upload`, see `client.transfer.diligence.upload_document` in `reference.md`.

### Webhooks

Verify webhook signatures against the original request body. Parsing the body and serializing it again can change the bytes.

## Update pagination logic

Paginated methods such as `transactions.get` and `institutions.get` return a pager instead of the response model, so code that reads `response.accounts` or `response.total_transactions` from a single call raises `AttributeError`. These methods return a `SyncPager`, or an `AsyncPager` on `AsyncPlaid`. `reference.md` lists their response model as the return type, not the pager.

<details>
<summary>Methods that return a pager</summary>

| Endpoint | Method |
| --- | --- |
| `/bank_transfer/event/list` | `client.bank_transfer.event.list` |
| `/bank_transfer/list` | `client.bank_transfer.list` |
| `/beacon/report/list` | `client.beacon_report.list` |
| `/beacon/report_syndication/list` | `client.beacon_report.syndication.list` |
| `/beacon/user/history/list` | `client.beacon_user.list_history` |
| `/dashboard_user/list` | `client.dashboard_user.list` |
| `/identity/match/list` | `client.identity.list_matches` |
| `/identity_verification/list` | `client.identity.verification.list` |
| `/institutions/get` | `client.institutions.get` |
| `/investments/transactions/get` | `client.investments.get_transactions` |
| `/item/activity/list` | `client.item.list_activity` |
| `/payment_initiation/payment/list` | `client.payment_initiation.list_payments` |
| `/payment_initiation/recipient/list` | `client.payment_initiation.list_recipients` |
| `/processor/investments/transactions/get` | `client.processor.get_investment_transactions` |
| `/processor/transactions/get` | `client.processor.get_transactions` |
| `/sandbox/transfer/test_clock/list` | `client.sandbox.list_transfer_test_clocks` |
| `/transactions/get` | `client.transactions.get` |
| `/transfer/event/list` | `client.transfer.event.list` |
| `/transfer/ledger/event/list` | `client.transfer.ledger.list_events` |
| `/transfer/list` | `client.transfer.list` |
| `/transfer/originator/list` | `client.transfer.originator.list` |
| `/transfer/recurring/list` | `client.transfer.recurring.list` |
| `/transfer/repayment/list` | `client.transfer.repayment.list` |
| `/transfer/repayment/return/list` | `client.transfer.repayment.list_returns` |
| `/transfer/sweep/list` | `client.transfer.sweep.list` |
| `/wallet/list` | `client.wallet.list` |
| `/wallet/transaction/list` | `client.wallet.list_transactions` |
| `/watchlist_screening/entity/history/list` | `client.watchlist_screening_entity.list_history` |
| `/watchlist_screening/entity/hit/list` | `client.watchlist_screening_entity.list_hits` |
| `/watchlist_screening/entity/list` | `client.watchlist_screening_entity.list` |
| `/watchlist_screening/entity/program/list` | `client.watchlist_screening_entity.list_programs` |
| `/watchlist_screening/entity/review/list` | `client.watchlist_screening_entity.list_reviews` |
| `/watchlist_screening/individual/history/list` | `client.watchlist_screening_individual.list_history` |
| `/watchlist_screening/individual/hit/list` | `client.watchlist_screening_individual.list_hits` |
| `/watchlist_screening/individual/list` | `client.watchlist_screening_individual.list` |
| `/watchlist_screening/individual/program/list` | `client.watchlist_screening_individual.list_programs` |
| `/watchlist_screening/individual/review/list` | `client.watchlist_screening_individual.list_reviews` |

</details>

A pager sends the first request when you call the method, so errors from the first page are raised there. Iterate over the pager to get every item from every page:

```python
pager = client.institutions.get(country_codes=["US"], count=100, offset=0)
for institution in pager:
    process(institution)
```

To read full pages rather than individual items:

```python
pager = client.transactions.get(
    access_token=access_token,
    start_date=start_date,
    end_date=end_date,
    options={"count": 100, "offset": 0},
)
total = pager.response.total_transactions
for page in pager.iter_pages():
    process(page.items)
```

- To make one request and read the whole response, use `pager.response`, and `pager.items` for its items.
- With `AsyncPlaid`, use `async for` over the pager or over `pager.iter_pages()`.
- Each loop over a pager sends the requests for later pages again. If the results fit in memory, call `list(pager)` once and reuse the list.
- A traversal stops when a page comes back empty, so reading every page sends one more request than there are pages of results.

### Sync transactions

`transactions.sync` returns `added`, `modified`, and `removed` lists rather than a pager, so keep your cursor loop. Save the final cursor only after you have applied the complete update:

```python
cursor = saved_cursor or ""
added, modified, removed = [], [], []

while True:
    page = client.transactions.sync(access_token=access_token, cursor=cursor)
    added.extend(page.added)
    modified.extend(page.modified)
    removed.extend(page.removed)
    cursor = page.next_cursor
    if not page.has_more:
        break

# Apply added, modified, and removed, then save cursor.
```

If the API returns `TRANSACTIONS_SYNC_MUTATION_DURING_PAGINATION`, discard the partial update and restart from the cursor you saved before the loop.

## Update error handling

Replace `except plaid.ApiException` with the new error classes. An error exposes the HTTP status as `status_code`, the parsed Plaid error as `body`, and the response headers as `headers`:

```python
import httpx

from plaid import PlaidError
from plaid.core.api_error import ApiError

try:
    response = client.accounts.get(access_token=access_token)
except ApiError as error:
    if isinstance(error.body, PlaidError):
        if error.body.error_code == "ITEM_LOGIN_REQUIRED":
            # Start your Link update mode flow.
            ...
        request_id = error.body.request_id
    status = error.status_code
    raise
except httpx.TransportError:
    # A timeout or connection error. The request may have reached Plaid.
    raise
```

Where you read `json.loads(e.body)["error_code"]`, read `error.body.error_code` after checking `isinstance(error.body, PlaidError)`. The check keeps the handler from failing on a response that isn't a Plaid error, and lets a type checker such as mypy or Pyright check the field names you read. `error_code` is a plain string, so a misspelled code value isn't caught.

`ApiError` is in `plaid.core.api_error`, and its subclasses are in `plaid.errors`:

| Status       | Error class (in `plaid.errors`) |
| ------------ | ------------------------------- |
| 400          | `BadRequestError`               |
| 401          | `UnauthorizedError`             |
| 429          | `TooManyRequestsError`          |
| Other 4xx    | `ClientRequestError`            |
| 500          | `InternalServerError`           |
| Other 5xx    | `ServerError`                   |

Each class is a direct subclass of `ApiError`. `BadRequestError` is not a subclass of `ClientRequestError`, and `InternalServerError` is not a subclass of `ServerError`, so `except ClientRequestError` doesn't catch a 400 and `except ServerError` doesn't catch a 500. To handle a range of statuses, catch `ApiError` and check `status_code`.

- `body` is a `PlaidError` model when the response is a Plaid error, and for any other JSON object, with missing fields set to `None`. When the response is not JSON, such as an error page from a proxy, the SDK raises `ApiError` itself and `body` is the response text. A JSON array or string body is passed through as a `list` or `str`, even on the typed subclasses. Check `body`'s type before reading its fields.
- A successful response that isn't valid JSON also raises `ApiError`, with a 2xx `status_code`.
- `headers` is a dictionary with lowercase keys, such as `error.headers.get("retry-after")`.
- Timeouts and connection errors are raised as `httpx` exceptions, subclasses of `httpx.TransportError`, rather than as `ApiError`.
- The error subclasses can't be unpickled. If you call the SDK in a `ProcessPoolExecutor` or `multiprocessing` worker, catch errors in the worker and return their `status_code` and `body.error_code` instead of re-raising, or the pool fails.

## Remove the legacy package

After you have migrated every call, remove the imports from `plaid.legacy` and the previous SDK's client.

## Getting help

For help with the Python SDK, open an issue in the [Plaid Python SDK repository](https://github.com/plaid/plaid-python/issues) and include the SDK version, endpoint, and request ID.
