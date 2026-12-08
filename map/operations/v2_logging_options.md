<!-- Generated file — do not edit; regenerated with the SDK. -->

# V2LoggingOptions — operations

Accessor: `client.v2_logging_options` · Source: `amazon_iot_core/apis/v2_logging_options.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.v2_logging_options.get_v2_logging_options2

- **Route**: `GET /v2LoggingOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_v2_logging_options2(*, verbose: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `verbose` — query
- **Returns (parsed)**: `GetV2LoggingOptionsResponse`
- **Returns (raw)**: `ApiResult[GetV2LoggingOptionsResponse, GetV2LoggingOptions2ErrorBody]`
- **Error**: `GetV2LoggingOptions2ErrorBody` — **Case A (typed)**
- **Error arms**: `NotConfiguredException` [404] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetV2LoggingOptionsResponse` | `amazon_iot_core/models/get_v2_logging_options_response.py` |
| `GetV2LoggingOptions2ErrorBody` | `amazon_iot_core/errors/get_v2_logging_options2_error.py` |
| `NotConfiguredException` | `amazon_iot_core/models/not_configured_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.v2_logging_options.set_v2_logging_options2

- **Route**: `POST /v2LoggingOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_v2_logging_options2(*, body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, SetV2LoggingOptions2ErrorBody]`
- **Error**: `SetV2LoggingOptions2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2LoggingOptionsRequest` | `amazon_iot_core/models/v2_logging_options_request.py` |
| `V2LoggingOptionsRequestDict` | `amazon_iot_core/models/v2_logging_options_request.py` |
| `SetV2LoggingOptions2ErrorBody` | `amazon_iot_core/errors/set_v2_logging_options2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

