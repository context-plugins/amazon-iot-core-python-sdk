<!-- Generated file — do not edit; regenerated with the SDK. -->

# Indexing — operations

Accessor: `client.indexing` · Source: `amazon_iot_core/apis/indexing.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.indexing.get_indexing_configuration

- **Route**: `GET /indexing/config`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_indexing_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetIndexingConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetIndexingConfigurationResponse, GetIndexingConfigurationErrorBody]`
- **Error**: `GetIndexingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIndexingConfigurationResponse` | `amazon_iot_core/models/get_indexing_configuration_response.py` |
| `GetIndexingConfigurationErrorBody` | `amazon_iot_core/errors/get_indexing_configuration_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.indexing.update_indexing_configuration

- **Route**: `POST /indexing/config`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_indexing_configuration(*, body: GetIndexingConfigurationResponse | GetIndexingConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateIndexingConfigurationErrorBody]`
- **Error**: `UpdateIndexingConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIndexingConfigurationResponse` | `amazon_iot_core/models/get_indexing_configuration_response.py` |
| `GetIndexingConfigurationResponseDict` | `amazon_iot_core/models/get_indexing_configuration_response.py` |
| `UpdateIndexingConfigurationErrorBody` | `amazon_iot_core/errors/update_indexing_configuration_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

