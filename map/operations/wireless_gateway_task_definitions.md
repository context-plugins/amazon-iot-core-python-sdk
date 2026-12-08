<!-- Generated file — do not edit; regenerated with the SDK. -->

# WirelessGatewayTaskDefinitions — operations

Accessor: `client.wireless_gateway_task_definitions` · Source: `amazon_iot_core/apis/wireless_gateway_task_definitions.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.wireless_gateway_task_definitions.create_wireless_gateway_task_definition

- **Route**: `POST /wireless-gateway-task-definitions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_wireless_gateway_task_definition(*, body: WirelessGatewayTaskDefinitionsRequest | WirelessGatewayTaskDefinitionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateWirelessGatewayTaskDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateWirelessGatewayTaskDefinitionResponse, CreateWirelessGatewayTaskDefinitionErrorBody]`
- **Error**: `CreateWirelessGatewayTaskDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessGatewayTaskDefinitionsRequest` | `amazon_iot_core/models/wireless_gateway_task_definitions_request.py` |
| `WirelessGatewayTaskDefinitionsRequestDict` | `amazon_iot_core/models/wireless_gateway_task_definitions_request.py` |
| `CreateWirelessGatewayTaskDefinitionResponse` | `amazon_iot_core/models/create_wireless_gateway_task_definition_response.py` |
| `CreateWirelessGatewayTaskDefinitionErrorBody` | `amazon_iot_core/errors/create_wireless_gateway_task_definition_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_gateway_task_definitions.delete_wireless_gateway_task_definition

- **Route**: `DELETE /wireless-gateway-task-definitions/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_wireless_gateway_task_definition(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWirelessGatewayTaskDefinitionErrorBody]`
- **Error**: `DeleteWirelessGatewayTaskDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWirelessGatewayTaskDefinitionErrorBody` | `amazon_iot_core/errors/delete_wireless_gateway_task_definition_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_gateway_task_definitions.get_wireless_gateway_task_definition

- **Route**: `GET /wireless-gateway-task-definitions/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_wireless_gateway_task_definition(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetWirelessGatewayTaskDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetWirelessGatewayTaskDefinitionResponse, GetWirelessGatewayTaskDefinitionErrorBody]`
- **Error**: `GetWirelessGatewayTaskDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWirelessGatewayTaskDefinitionResponse` | `amazon_iot_core/models/get_wireless_gateway_task_definition_response.py` |
| `GetWirelessGatewayTaskDefinitionErrorBody` | `amazon_iot_core/errors/get_wireless_gateway_task_definition_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_gateway_task_definitions.list_wireless_gateway_task_definitions

- **Route**: `GET /wireless-gateway-task-definitions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_wireless_gateway_task_definitions(*, max_results: int | None = None, next_token: str | None = None, task_definition_type: TaskDefinitionTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `task_definition_type` — query `taskDefinitionType`
- **Returns (parsed)**: `ListWirelessGatewayTaskDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListWirelessGatewayTaskDefinitionsResponse, ListWirelessGatewayTaskDefinitionsErrorBody]`
- **Error**: `ListWirelessGatewayTaskDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TaskDefinitionTypeOrStr` | `amazon_iot_core/models/enums/task_definition_type.py` |
| `ListWirelessGatewayTaskDefinitionsResponse` | `amazon_iot_core/models/list_wireless_gateway_task_definitions_response.py` |
| `ListWirelessGatewayTaskDefinitionsErrorBody` | `amazon_iot_core/errors/list_wireless_gateway_task_definitions_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

