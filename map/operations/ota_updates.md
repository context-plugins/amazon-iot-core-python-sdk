<!-- Generated file — do not edit; regenerated with the SDK. -->

# OtaUpdates — operations

Accessor: `client.ota_updates` · Source: `amazon_iot_core/apis/ota_updates.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ota_updates.create_ota_update

- **Route**: `POST /otaUpdates/{otaUpdateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ota_update(ota_update_id: str, *, body: OtaUpdatesRequest | OtaUpdatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ota_update_id`
- **Params**: `ota_update_id` — path `otaUpdateId` · `body` — JSON body
- **Returns (parsed)**: `CreateOtaUpdateResponse`
- **Returns (raw)**: `ApiResult[CreateOtaUpdateResponse, CreateOtaUpdateErrorBody]`
- **Error**: `CreateOtaUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OtaUpdatesRequest` | `amazon_iot_core/models/ota_updates_request.py` |
| `OtaUpdatesRequestDict` | `amazon_iot_core/models/ota_updates_request.py` |
| `CreateOtaUpdateResponse` | `amazon_iot_core/models/create_ota_update_response.py` |
| `CreateOtaUpdateErrorBody` | `amazon_iot_core/errors/create_ota_update_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.ota_updates.delete_ota_update

- **Route**: `DELETE /otaUpdates/{otaUpdateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ota_update(ota_update_id: str, *, delete_stream: bool | None = None, force_delete_aws_job: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ota_update_id`
- **Params**: `ota_update_id` — path `otaUpdateId` · `delete_stream` — query `deleteStream` · `force_delete_aws_job` — query `forceDeleteAWSJob`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteOtaUpdateErrorBody]`
- **Error**: `DeleteOtaUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `VersionConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteOtaUpdateErrorBody` | `amazon_iot_core/errors/delete_ota_update_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.ota_updates.get_ota_update

- **Route**: `GET /otaUpdates/{otaUpdateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ota_update(ota_update_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ota_update_id`
- **Params**: `ota_update_id` — path `otaUpdateId`
- **Returns (parsed)**: `GetOtaUpdateResponse`
- **Returns (raw)**: `ApiResult[GetOtaUpdateResponse, GetOtaUpdateErrorBody]`
- **Error**: `GetOtaUpdateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetOtaUpdateResponse` | `amazon_iot_core/models/get_ota_update_response.py` |
| `GetOtaUpdateErrorBody` | `amazon_iot_core/errors/get_ota_update_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.ota_updates.list_ota_updates

- **Route**: `GET /otaUpdates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_ota_updates(*, max_results: int | None = None, next_token: str | None = None, ota_update_status: OtaUpdateStatusListOtaUpdatesOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `ota_update_status` — query `otaUpdateStatus`
- **Returns (parsed)**: `ListOtaUpdatesResponse`
- **Returns (raw)**: `ApiResult[ListOtaUpdatesResponse, ListOtaUpdatesErrorBody]`
- **Error**: `ListOtaUpdatesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OtaUpdateStatusListOtaUpdatesOrStr` | `amazon_iot_core/models/enums/ota_update_status_list_ota_updates.py` |
| `ListOtaUpdatesResponse` | `amazon_iot_core/models/list_ota_updates_response.py` |
| `ListOtaUpdatesErrorBody` | `amazon_iot_core/errors/list_ota_updates_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

