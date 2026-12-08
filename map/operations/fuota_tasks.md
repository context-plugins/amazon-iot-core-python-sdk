<!-- Generated file — do not edit; regenerated with the SDK. -->

# FuotaTasks — operations

Accessor: `client.fuota_tasks` · Source: `amazon_iot_core/apis/fuota_tasks.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fuota_tasks.create_fuota_task

- **Route**: `POST /fuota-tasks`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_fuota_task(*, body: FuotaTasksRequest | FuotaTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateFuotaTaskResponse`
- **Returns (raw)**: `ApiResult[CreateFuotaTaskResponse, CreateFuotaTaskErrorBody]`
- **Error**: `CreateFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FuotaTasksRequest` | `amazon_iot_core/models/fuota_tasks_request.py` |
| `FuotaTasksRequestDict` | `amazon_iot_core/models/fuota_tasks_request.py` |
| `CreateFuotaTaskResponse` | `amazon_iot_core/models/create_fuota_task_response.py` |
| `CreateFuotaTaskErrorBody` | `amazon_iot_core/errors/create_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.fuota_tasks.delete_fuota_task

- **Route**: `DELETE /fuota-tasks/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_fuota_task(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFuotaTaskErrorBody]`
- **Error**: `DeleteFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFuotaTaskErrorBody` | `amazon_iot_core/errors/delete_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.fuota_tasks.get_fuota_task

- **Route**: `GET /fuota-tasks/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_fuota_task(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetFuotaTaskResponse`
- **Returns (raw)**: `ApiResult[GetFuotaTaskResponse, GetFuotaTaskErrorBody]`
- **Error**: `GetFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFuotaTaskResponse` | `amazon_iot_core/models/get_fuota_task_response.py` |
| `GetFuotaTaskErrorBody` | `amazon_iot_core/errors/get_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.fuota_tasks.list_fuota_tasks

- **Route**: `GET /fuota-tasks`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_fuota_tasks(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListFuotaTasksResponse`
- **Returns (raw)**: `ApiResult[ListFuotaTasksResponse, ListFuotaTasksErrorBody]`
- **Error**: `ListFuotaTasksErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFuotaTasksResponse` | `amazon_iot_core/models/list_fuota_tasks_response.py` |
| `ListFuotaTasksErrorBody` | `amazon_iot_core/errors/list_fuota_tasks_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.fuota_tasks.start_fuota_task

- **Route**: `PUT /fuota-tasks/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_fuota_task(id_: str, *, body: FuotaTasksRequestStartFuotaTask | FuotaTasksRequestStartFuotaTaskDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartFuotaTaskErrorBody]`
- **Error**: `StartFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FuotaTasksRequestStartFuotaTask` | `amazon_iot_core/models/fuota_tasks_request_start_fuota_task.py` |
| `FuotaTasksRequestStartFuotaTaskDict` | `amazon_iot_core/models/fuota_tasks_request_start_fuota_task.py` |
| `StartFuotaTaskErrorBody` | `amazon_iot_core/errors/start_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.fuota_tasks.update_fuota_task

- **Route**: `PATCH /fuota-tasks/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_fuota_task(id_: str, *, body: FuotaTasksRequestUpdateFuotaTask | FuotaTasksRequestUpdateFuotaTaskDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateFuotaTaskErrorBody]`
- **Error**: `UpdateFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FuotaTasksRequestUpdateFuotaTask` | `amazon_iot_core/models/fuota_tasks_request_update_fuota_task.py` |
| `FuotaTasksRequestUpdateFuotaTaskDict` | `amazon_iot_core/models/fuota_tasks_request_update_fuota_task.py` |
| `UpdateFuotaTaskErrorBody` | `amazon_iot_core/errors/update_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

