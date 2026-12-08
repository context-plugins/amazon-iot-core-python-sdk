<!-- Generated file — do not edit; regenerated with the SDK. -->

# LogLevels — operations

Accessor: `client.log_levels` · Source: `amazon_iot_core/apis/log_levels.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.log_levels.get_log_levels_by_resource_types

- **Route**: `GET /log-levels`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_log_levels_by_resource_types(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetLogLevelsByResourceTypesResponse`
- **Returns (raw)**: `ApiResult[GetLogLevelsByResourceTypesResponse, GetLogLevelsByResourceTypesErrorBody]`
- **Error**: `GetLogLevelsByResourceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLogLevelsByResourceTypesResponse` | `amazon_iot_core/models/get_log_levels_by_resource_types_response.py` |
| `GetLogLevelsByResourceTypesErrorBody` | `amazon_iot_core/errors/get_log_levels_by_resource_types_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.log_levels.get_resource_log_level

- **Route**: `GET /log-levels/{ResourceIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_resource_log_level(resource_identifier: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_identifier`, `resource_type`
- **Params**: `resource_identifier` — path `ResourceIdentifier` · `resource_type` — query `resourceType`
- **Returns (parsed)**: `GetResourceLogLevelResponse`
- **Returns (raw)**: `ApiResult[GetResourceLogLevelResponse, GetResourceLogLevelErrorBody]`
- **Error**: `GetResourceLogLevelErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourceLogLevelResponse` | `amazon_iot_core/models/get_resource_log_level_response.py` |
| `GetResourceLogLevelErrorBody` | `amazon_iot_core/errors/get_resource_log_level_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.log_levels.put_resource_log_level

- **Route**: `PUT /log-levels/{ResourceIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_resource_log_level(resource_identifier: str, resource_type: str, *, body: LogLevelsRequestPutResourceLogLevel | LogLevelsRequestPutResourceLogLevelDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_identifier`, `resource_type`
- **Params**: `resource_identifier` — path `ResourceIdentifier` · `resource_type` — query `resourceType` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutResourceLogLevelErrorBody]`
- **Error**: `PutResourceLogLevelErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LogLevelsRequestPutResourceLogLevel` | `amazon_iot_core/models/log_levels_request_put_resource_log_level.py` |
| `LogLevelsRequestPutResourceLogLevelDict` | `amazon_iot_core/models/log_levels_request_put_resource_log_level.py` |
| `PutResourceLogLevelErrorBody` | `amazon_iot_core/errors/put_resource_log_level_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.log_levels.reset_all_resource_log_levels

- **Route**: `DELETE /log-levels`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def reset_all_resource_log_levels(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ResetAllResourceLogLevelsErrorBody]`
- **Error**: `ResetAllResourceLogLevelsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResetAllResourceLogLevelsErrorBody` | `amazon_iot_core/errors/reset_all_resource_log_levels_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.log_levels.reset_resource_log_level

- **Route**: `DELETE /log-levels/{ResourceIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def reset_resource_log_level(resource_identifier: str, resource_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_identifier`, `resource_type`
- **Params**: `resource_identifier` — path `ResourceIdentifier` · `resource_type` — query `resourceType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ResetResourceLogLevelErrorBody]`
- **Error**: `ResetResourceLogLevelErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResetResourceLogLevelErrorBody` | `amazon_iot_core/errors/reset_resource_log_level_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.log_levels.update_log_levels_by_resource_types

- **Route**: `POST /log-levels`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_log_levels_by_resource_types(*, body: GetLogLevelsByResourceTypesResponse | GetLogLevelsByResourceTypesResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateLogLevelsByResourceTypesErrorBody]`
- **Error**: `UpdateLogLevelsByResourceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLogLevelsByResourceTypesResponse` | `amazon_iot_core/models/get_log_levels_by_resource_types_response.py` |
| `GetLogLevelsByResourceTypesResponseDict` | `amazon_iot_core/models/get_log_levels_by_resource_types_response.py` |
| `UpdateLogLevelsByResourceTypesErrorBody` | `amazon_iot_core/errors/update_log_levels_by_resource_types_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

