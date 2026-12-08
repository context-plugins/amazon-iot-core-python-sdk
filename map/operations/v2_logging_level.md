<!-- Generated file — do not edit; regenerated with the SDK. -->

# V2LoggingLevel — operations

Accessor: `client.v2_logging_level` · Source: `amazon_iot_core/apis/v2_logging_level.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.v2_logging_level.delete_v2_logging_level2

- **Route**: `DELETE /v2LoggingLevel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_v2_logging_level2(target_type: TargetTypeVariantQipmwbOrStr, target_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `target_type`, `target_name`
- **Params**: `target_type` — query `targetType` · `target_name` — query `targetName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteV2LoggingLevel2ErrorBody]`
- **Error**: `DeleteV2LoggingLevel2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TargetTypeVariantQipmwbOrStr` | `amazon_iot_core/models/enums/target_type_variant_qipmwb.py` |
| `DeleteV2LoggingLevel2ErrorBody` | `amazon_iot_core/errors/delete_v2_logging_level2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.v2_logging_level.list_v2_logging_levels2

- **Route**: `GET /v2LoggingLevel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_v2_logging_levels2(*, target_type: TargetTypeVariantQipmwbOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `target_type` — query `targetType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListV2LoggingLevelsResponse`
- **Returns (raw)**: `ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevels2ErrorBody]`
- **Error**: `ListV2LoggingLevels2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `NotConfiguredException` [404] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TargetTypeVariantQipmwbOrStr` | `amazon_iot_core/models/enums/target_type_variant_qipmwb.py` |
| `ListV2LoggingLevelsResponse` | `amazon_iot_core/models/list_v2_logging_levels_response.py` |
| `ListV2LoggingLevels2ErrorBody` | `amazon_iot_core/errors/list_v2_logging_levels2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `NotConfiguredException` | `amazon_iot_core/models/not_configured_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.v2_logging_level.set_v2_logging_level2

- **Route**: `POST /v2LoggingLevel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_v2_logging_level2(*, body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, SetV2LoggingLevel2ErrorBody]`
- **Error**: `SetV2LoggingLevel2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `NotConfiguredException` [404] · `LimitExceededException` [410] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2LoggingLevelRequest` | `amazon_iot_core/models/v2_logging_level_request.py` |
| `V2LoggingLevelRequestDict` | `amazon_iot_core/models/v2_logging_level_request.py` |
| `SetV2LoggingLevel2ErrorBody` | `amazon_iot_core/errors/set_v2_logging_level2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `NotConfiguredException` | `amazon_iot_core/models/not_configured_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

