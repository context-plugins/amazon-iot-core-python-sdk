<!-- Generated file — do not edit; regenerated with the SDK. -->

# Data — operations

Accessor: `client.data` · Source: `amazon_iot_core/apis/data.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data.delete_queued_messages

- **Route**: `DELETE /wireless-devices/{Id}/data`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_queued_messages(id_: str, message_id: str, *, wireless_device_type: WirelessDeviceTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `message_id`
- **Params**: `id_` — path `Id` · `message_id` — query `messageId` · `wireless_device_type` — query `WirelessDeviceType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteQueuedMessagesErrorBody]`
- **Error**: `DeleteQueuedMessagesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDeviceTypeOrStr` | `amazon_iot_core/models/enums/wireless_device_type.py` |
| `DeleteQueuedMessagesErrorBody` | `amazon_iot_core/errors/delete_queued_messages_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.data.list_queued_messages

- **Route**: `GET /wireless-devices/{Id}/data`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_queued_messages(id_: str, *, next_token: str | None = None, max_results: int | None = None, wireless_device_type: WirelessDeviceTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `wireless_device_type` — query `WirelessDeviceType`
- **Returns (parsed)**: `ListQueuedMessagesResponse`
- **Returns (raw)**: `ApiResult[ListQueuedMessagesResponse, ListQueuedMessagesErrorBody]`
- **Error**: `ListQueuedMessagesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDeviceTypeOrStr` | `amazon_iot_core/models/enums/wireless_device_type.py` |
| `ListQueuedMessagesResponse` | `amazon_iot_core/models/list_queued_messages_response.py` |
| `ListQueuedMessagesErrorBody` | `amazon_iot_core/errors/list_queued_messages_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.data.send_data_to_multicast_group

- **Route**: `POST /multicast-groups/{Id}/data`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def send_data_to_multicast_group(id_: str, *, body: MulticastGroupsDataRequest | MulticastGroupsDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `SendDataToMulticastGroupResponse`
- **Returns (raw)**: `ApiResult[SendDataToMulticastGroupResponse, SendDataToMulticastGroupErrorBody]`
- **Error**: `SendDataToMulticastGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MulticastGroupsDataRequest` | `amazon_iot_core/models/multicast_groups_data_request.py` |
| `MulticastGroupsDataRequestDict` | `amazon_iot_core/models/multicast_groups_data_request.py` |
| `SendDataToMulticastGroupResponse` | `amazon_iot_core/models/send_data_to_multicast_group_response.py` |
| `SendDataToMulticastGroupErrorBody` | `amazon_iot_core/errors/send_data_to_multicast_group_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.data.send_data_to_wireless_device

- **Route**: `POST /wireless-devices/{Id}/data`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def send_data_to_wireless_device(id_: str, *, body: WirelessDevicesDataRequest | WirelessDevicesDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `SendDataToWirelessDeviceResponse`
- **Returns (raw)**: `ApiResult[SendDataToWirelessDeviceResponse, SendDataToWirelessDeviceErrorBody]`
- **Error**: `SendDataToWirelessDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDevicesDataRequest` | `amazon_iot_core/models/wireless_devices_data_request.py` |
| `WirelessDevicesDataRequestDict` | `amazon_iot_core/models/wireless_devices_data_request.py` |
| `SendDataToWirelessDeviceResponse` | `amazon_iot_core/models/send_data_to_wireless_device_response.py` |
| `SendDataToWirelessDeviceErrorBody` | `amazon_iot_core/errors/send_data_to_wireless_device_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

