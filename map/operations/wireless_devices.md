<!-- Generated file — do not edit; regenerated with the SDK. -->

# WirelessDevices — operations

Accessor: `client.wireless_devices` · Source: `amazon_iot_core/apis/wireless_devices.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.wireless_devices.associate_wireless_device_with_fuota_task2

- **Route**: `PUT /fuota-tasks/{Id}/wireless-device`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_wireless_device_with_fuota_task2(id_: str, *, body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateWirelessDeviceWithFuotaTask2ErrorBody]`
- **Error**: `AssociateWirelessDeviceWithFuotaTask2ErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FuotaTasksWirelessDeviceRequest` | `amazon_iot_core/models/fuota_tasks_wireless_device_request.py` |
| `FuotaTasksWirelessDeviceRequestDict` | `amazon_iot_core/models/fuota_tasks_wireless_device_request.py` |
| `AssociateWirelessDeviceWithFuotaTask2ErrorBody` | `amazon_iot_core/errors/associate_wireless_device_with_fuota_task2_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_devices.associate_wireless_device_with_multicast_group2

- **Route**: `PUT /multicast-groups/{Id}/wireless-device`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_wireless_device_with_multicast_group2(id_: str, *, body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateWirelessDeviceWithMulticastGroup2ErrorBody]`
- **Error**: `AssociateWirelessDeviceWithMulticastGroup2ErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MulticastGroupsWirelessDeviceRequest` | `amazon_iot_core/models/multicast_groups_wireless_device_request.py` |
| `MulticastGroupsWirelessDeviceRequestDict` | `amazon_iot_core/models/multicast_groups_wireless_device_request.py` |
| `AssociateWirelessDeviceWithMulticastGroup2ErrorBody` | `amazon_iot_core/errors/associate_wireless_device_with_multicast_group2_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_devices.create_wireless_device

- **Route**: `POST /wireless-devices`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_wireless_device(*, body: WirelessDevicesRequest | WirelessDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateWirelessDeviceResponse`
- **Returns (raw)**: `ApiResult[CreateWirelessDeviceResponse, CreateWirelessDeviceErrorBody]`
- **Error**: `CreateWirelessDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDevicesRequest` | `amazon_iot_core/models/wireless_devices_request.py` |
| `WirelessDevicesRequestDict` | `amazon_iot_core/models/wireless_devices_request.py` |
| `CreateWirelessDeviceResponse` | `amazon_iot_core/models/create_wireless_device_response.py` |
| `CreateWirelessDeviceErrorBody` | `amazon_iot_core/errors/create_wireless_device_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_devices.delete_wireless_device

- **Route**: `DELETE /wireless-devices/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_wireless_device(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteWirelessDeviceErrorBody]`
- **Error**: `DeleteWirelessDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteWirelessDeviceErrorBody` | `amazon_iot_core/errors/delete_wireless_device_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_devices.disassociate_wireless_device_from_fuota_task

- **Route**: `DELETE /fuota-tasks/{Id}/wireless-devices/{WirelessDeviceId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def disassociate_wireless_device_from_fuota_task(id_: str, wireless_device_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `wireless_device_id`
- **Params**: `id_` — path `Id` · `wireless_device_id` — path `WirelessDeviceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateWirelessDeviceFromFuotaTaskErrorBody]`
- **Error**: `DisassociateWirelessDeviceFromFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateWirelessDeviceFromFuotaTaskErrorBody` | `amazon_iot_core/errors/disassociate_wireless_device_from_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_devices.disassociate_wireless_device_from_multicast_group

- **Route**: `DELETE /multicast-groups/{Id}/wireless-devices/{WirelessDeviceId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def disassociate_wireless_device_from_multicast_group(id_: str, wireless_device_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `wireless_device_id`
- **Params**: `id_` — path `Id` · `wireless_device_id` — path `WirelessDeviceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateWirelessDeviceFromMulticastGroupErrorBody]`
- **Error**: `DisassociateWirelessDeviceFromMulticastGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateWirelessDeviceFromMulticastGroupErrorBody` | `amazon_iot_core/errors/disassociate_wireless_device_from_multicast_group_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_devices.get_wireless_device

- **Route**: `GET /wireless-devices/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_wireless_device(identifier: str, identifier_type: IdentifierTypeAwsIoTWirelessDevicesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `identifier_type`
- **Params**: `identifier` — path `Identifier` · `identifier_type` — query `identifierType`
- **Returns (parsed)**: `GetWirelessDeviceResponse`
- **Returns (raw)**: `ApiResult[GetWirelessDeviceResponse, GetWirelessDeviceErrorBody]`
- **Error**: `GetWirelessDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentifierTypeAwsIoTWirelessDevicesApiOrStr` | `amazon_iot_core/models/enums/identifier_type_aws_io_t_wireless_devices_api.py` |
| `GetWirelessDeviceResponse` | `amazon_iot_core/models/get_wireless_device_response.py` |
| `GetWirelessDeviceErrorBody` | `amazon_iot_core/errors/get_wireless_device_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_devices.list_wireless_devices

- **Route**: `GET /wireless-devices`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_wireless_devices(*, max_results: int | None = None, next_token: str | None = None, destination_name: str | None = None, device_profile_id: str | None = None, service_profile_id: str | None = None, wireless_device_type: WirelessDeviceTypeOrStr | None = None, fuota_task_id: str | None = None, multicast_group_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `destination_name` — query `destinationName` · `device_profile_id` — query `deviceProfileId` · `service_profile_id` — query `serviceProfileId` · `wireless_device_type` — query `wirelessDeviceType` · `fuota_task_id` — query `fuotaTaskId` · `multicast_group_id` — query `multicastGroupId`
- **Returns (parsed)**: `ListWirelessDevicesResponse`
- **Returns (raw)**: `ApiResult[ListWirelessDevicesResponse, ListWirelessDevicesErrorBody]`
- **Error**: `ListWirelessDevicesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDeviceTypeOrStr` | `amazon_iot_core/models/enums/wireless_device_type.py` |
| `ListWirelessDevicesResponse` | `amazon_iot_core/models/list_wireless_devices_response.py` |
| `ListWirelessDevicesErrorBody` | `amazon_iot_core/errors/list_wireless_devices_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.wireless_devices.update_wireless_device

- **Route**: `PATCH /wireless-devices/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_wireless_device(id_: str, *, body: WirelessDevicesRequestUpdateWirelessDevice | WirelessDevicesRequestUpdateWirelessDeviceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateWirelessDeviceErrorBody]`
- **Error**: `UpdateWirelessDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDevicesRequestUpdateWirelessDevice` | `amazon_iot_core/models/wireless_devices_request_update_wireless_device.py` |
| `WirelessDevicesRequestUpdateWirelessDeviceDict` | `amazon_iot_core/models/wireless_devices_request_update_wireless_device.py` |
| `UpdateWirelessDeviceErrorBody` | `amazon_iot_core/errors/update_wireless_device_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

