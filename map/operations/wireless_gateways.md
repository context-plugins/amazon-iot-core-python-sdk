<!-- Generated file — do not edit; regenerated with the SDK. -->

# WirelessGateways — operations

Accessor: `client.wireless_gateways` · Source: `amazon_iot_core/apis/wireless_gateways.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.wireless_gateways.create_wireless_gateway

- **Route**: `POST /wireless-gateways`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_wireless_gateway(*, body: WirelessGatewaysRequest | WirelessGatewaysRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateWirelessGatewayResponse`
- **Returns (raw)**: `ApiResult[CreateWirelessGatewayResponse, CreateWirelessGatewayErrorBody]`
- **Error**: `CreateWirelessGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessGatewaysRequest` | `amazon_iot_core/models/wireless_gateways_request.py` |
| `WirelessGatewaysRequestDict` | `amazon_iot_core/models/wireless_gateways_request.py` |
| `CreateWirelessGatewayResponse` | `amazon_iot_core/models/create_wireless_gateway_response.py` |
| `CreateWirelessGatewayErrorBody` | `amazon_iot_core/errors/create_wireless_gateway_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_gateways.delete_wireless_gateway

- **Route**: `DELETE /wireless-gateways/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_wireless_gateway(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWirelessGatewayErrorBody]`
- **Error**: `DeleteWirelessGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWirelessGatewayErrorBody` | `amazon_iot_core/errors/delete_wireless_gateway_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_gateways.get_wireless_gateway

- **Route**: `GET /wireless-gateways/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_wireless_gateway(identifier: str, identifier_type: IdentifierTypeAwsIoTWirelessGatewaysApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `identifier_type`
- **Params**: `identifier` — path `Identifier` · `identifier_type` — query `identifierType`
- **Returns (parsed)**: `GetWirelessGatewayResponse`
- **Returns (raw)**: `ApiResult[GetWirelessGatewayResponse, GetWirelessGatewayErrorBody]`
- **Error**: `GetWirelessGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentifierTypeAwsIoTWirelessGatewaysApiOrStr` | `amazon_iot_core/models/enums/identifier_type_aws_io_t_wireless_gateways_api.py` |
| `GetWirelessGatewayResponse` | `amazon_iot_core/models/get_wireless_gateway_response.py` |
| `GetWirelessGatewayErrorBody` | `amazon_iot_core/errors/get_wireless_gateway_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_gateways.list_wireless_gateways

- **Route**: `GET /wireless-gateways`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_wireless_gateways(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListWirelessGatewaysResponse`
- **Returns (raw)**: `ApiResult[ListWirelessGatewaysResponse, ListWirelessGatewaysErrorBody]`
- **Error**: `ListWirelessGatewaysErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWirelessGatewaysResponse` | `amazon_iot_core/models/list_wireless_gateways_response.py` |
| `ListWirelessGatewaysErrorBody` | `amazon_iot_core/errors/list_wireless_gateways_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_gateways.update_wireless_gateway

- **Route**: `PATCH /wireless-gateways/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_wireless_gateway(id_: str, *, body: WirelessGatewaysRequestUpdateWirelessGateway | WirelessGatewaysRequestUpdateWirelessGatewayDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateWirelessGatewayErrorBody]`
- **Error**: `UpdateWirelessGatewayErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessGatewaysRequestUpdateWirelessGateway` | `amazon_iot_core/models/wireless_gateways_request_update_wireless_gateway.py` |
| `WirelessGatewaysRequestUpdateWirelessGatewayDict` | `amazon_iot_core/models/wireless_gateways_request_update_wireless_gateway.py` |
| `UpdateWirelessGatewayErrorBody` | `amazon_iot_core/errors/update_wireless_gateway_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

