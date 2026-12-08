<!-- Generated file — do not edit; regenerated with the SDK. -->

# LoggingOptionsApi — operations

Accessor: `client.logging_options_api` · Source: `amazon_iot_core/apis/logging_options_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.logging_options_api.get_logging_options

- **Route**: `GET /loggingOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_logging_options(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetLoggingOptionsResponse`
- **Returns (raw)**: `ApiResult[GetLoggingOptionsResponse, GetLoggingOptionsErrorBody]`
- **Error**: `GetLoggingOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLoggingOptionsResponse` | `amazon_iot_core/models/get_logging_options_response.py` |
| `GetLoggingOptionsErrorBody` | `amazon_iot_core/errors/get_logging_options_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.logging_options_api.set_logging_options

- **Route**: `POST /loggingOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_logging_options(*, body: LoggingOptionsPayload | LoggingOptionsPayloadDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, SetLoggingOptionsErrorBody]`
- **Error**: `SetLoggingOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LoggingOptionsPayload` | `amazon_iot_core/models/logging_options_payload.py` |
| `LoggingOptionsPayloadDict` | `amazon_iot_core/models/logging_options_payload.py` |
| `SetLoggingOptionsErrorBody` | `amazon_iot_core/errors/set_logging_options_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

