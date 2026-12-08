<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tasks — operations

Accessor: `client.tasks` · Source: `amazon_iot_core/apis/tasks.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tasks.create_wireless_gateway_task

- **Route**: `POST /wireless-gateways/{Id}/tasks`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_wireless_gateway_task(id_: str, *, body: WirelessGatewaysTasksRequest | WirelessGatewaysTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `CreateWirelessGatewayTaskResponse`
- **Returns (raw)**: `ApiResult[CreateWirelessGatewayTaskResponse, CreateWirelessGatewayTaskErrorBody]`
- **Error**: `CreateWirelessGatewayTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessGatewaysTasksRequest` | `amazon_iot_core/models/wireless_gateways_tasks_request.py` |
| `WirelessGatewaysTasksRequestDict` | `amazon_iot_core/models/wireless_gateways_tasks_request.py` |
| `CreateWirelessGatewayTaskResponse` | `amazon_iot_core/models/create_wireless_gateway_task_response.py` |
| `CreateWirelessGatewayTaskErrorBody` | `amazon_iot_core/errors/create_wireless_gateway_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.tasks.delete_wireless_gateway_task

- **Route**: `DELETE /wireless-gateways/{Id}/tasks`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_wireless_gateway_task(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWirelessGatewayTaskErrorBody]`
- **Error**: `DeleteWirelessGatewayTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWirelessGatewayTaskErrorBody` | `amazon_iot_core/errors/delete_wireless_gateway_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.tasks.get_wireless_gateway_task

- **Route**: `GET /wireless-gateways/{Id}/tasks`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_wireless_gateway_task(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetWirelessGatewayTaskResponse`
- **Returns (raw)**: `ApiResult[GetWirelessGatewayTaskResponse, GetWirelessGatewayTaskErrorBody]`
- **Error**: `GetWirelessGatewayTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWirelessGatewayTaskResponse` | `amazon_iot_core/models/get_wireless_gateway_task_response.py` |
| `GetWirelessGatewayTaskErrorBody` | `amazon_iot_core/errors/get_wireless_gateway_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

