<!-- Generated file — do not edit; regenerated with the SDK. -->

# WirelessDeviceImportTaskApi — operations

Accessor: `client.wireless_device_import_task_api` · Source: `amazon_iot_core/apis/wireless_device_import_task_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.wireless_device_import_task_api.delete_wireless_device_import_task

- **Route**: `DELETE /wireless_device_import_task/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_wireless_device_import_task(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWirelessDeviceImportTaskErrorBody]`
- **Error**: `DeleteWirelessDeviceImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWirelessDeviceImportTaskErrorBody` | `amazon_iot_core/errors/delete_wireless_device_import_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_device_import_task_api.get_wireless_device_import_task

- **Route**: `GET /wireless_device_import_task/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_wireless_device_import_task(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetWirelessDeviceImportTaskResponse`
- **Returns (raw)**: `ApiResult[GetWirelessDeviceImportTaskResponse, GetWirelessDeviceImportTaskErrorBody]`
- **Error**: `GetWirelessDeviceImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWirelessDeviceImportTaskResponse` | `amazon_iot_core/models/get_wireless_device_import_task_response.py` |
| `GetWirelessDeviceImportTaskErrorBody` | `amazon_iot_core/errors/get_wireless_device_import_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_device_import_task_api.list_devices_for_wireless_device_import_task

- **Route**: `GET /wireless_device_import_task`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_devices_for_wireless_device_import_task(id_: str, *, max_results: int | None = None, next_token: str | None = None, status: StatusListDevicesForWirelessDeviceImportTaskOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — query `id` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `status` — query
- **Returns (parsed)**: `ListDevicesForWirelessDeviceImportTaskResponse`
- **Returns (raw)**: `ApiResult[ListDevicesForWirelessDeviceImportTaskResponse, ListDevicesForWirelessDeviceImportTaskErrorBody]`
- **Error**: `ListDevicesForWirelessDeviceImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListDevicesForWirelessDeviceImportTaskOrStr` | `amazon_iot_core/models/enums/status_list_devices_for_wireless_device_import_task.py` |
| `ListDevicesForWirelessDeviceImportTaskResponse` | `amazon_iot_core/models/list_devices_for_wireless_device_import_task_response.py` |
| `ListDevicesForWirelessDeviceImportTaskErrorBody` | `amazon_iot_core/errors/list_devices_for_wireless_device_import_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_device_import_task_api.list_wireless_device_import_tasks2

- **Route**: `GET /wireless_device_import_tasks`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_wireless_device_import_tasks2(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListWirelessDeviceImportTasksResponse`
- **Returns (raw)**: `ApiResult[ListWirelessDeviceImportTasksResponse, ListWirelessDeviceImportTasks2ErrorBody]`
- **Error**: `ListWirelessDeviceImportTasks2ErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWirelessDeviceImportTasksResponse` | `amazon_iot_core/models/list_wireless_device_import_tasks_response.py` |
| `ListWirelessDeviceImportTasks2ErrorBody` | `amazon_iot_core/errors/list_wireless_device_import_tasks2_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_device_import_task_api.start_wireless_device_import_task

- **Route**: `POST /wireless_device_import_task`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_wireless_device_import_task(*, body: WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask | WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartWirelessDeviceImportTaskResponse`
- **Returns (raw)**: `ApiResult[StartWirelessDeviceImportTaskResponse, StartWirelessDeviceImportTaskErrorBody]`
- **Error**: `StartWirelessDeviceImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask` | `amazon_iot_core/models/wireless_device_import_task_request_start_wireless_device_import_task.py` |
| `WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict` | `amazon_iot_core/models/wireless_device_import_task_request_start_wireless_device_import_task.py` |
| `StartWirelessDeviceImportTaskResponse` | `amazon_iot_core/models/start_wireless_device_import_task_response.py` |
| `StartWirelessDeviceImportTaskErrorBody` | `amazon_iot_core/errors/start_wireless_device_import_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_device_import_task_api.update_wireless_device_import_task

- **Route**: `PATCH /wireless_device_import_task/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_wireless_device_import_task(id_: str, *, body: WirelessDeviceImportTaskRequest | WirelessDeviceImportTaskRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateWirelessDeviceImportTaskErrorBody]`
- **Error**: `UpdateWirelessDeviceImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDeviceImportTaskRequest` | `amazon_iot_core/models/wireless_device_import_task_request.py` |
| `WirelessDeviceImportTaskRequestDict` | `amazon_iot_core/models/wireless_device_import_task_request.py` |
| `UpdateWirelessDeviceImportTaskErrorBody` | `amazon_iot_core/errors/update_wireless_device_import_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

