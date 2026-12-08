<!-- Generated file — do not edit; regenerated with the SDK. -->

# DeviceProfiles — operations

Accessor: `client.device_profiles` · Source: `amazon_iot_core/apis/device_profiles.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.device_profiles.create_device_profile

- **Route**: `POST /device-profiles`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_device_profile(*, body: DeviceProfilesRequest | DeviceProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDeviceProfileResponse`
- **Returns (raw)**: `ApiResult[CreateDeviceProfileResponse, CreateDeviceProfileErrorBody]`
- **Error**: `CreateDeviceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeviceProfilesRequest` | `amazon_iot_core/models/device_profiles_request.py` |
| `DeviceProfilesRequestDict` | `amazon_iot_core/models/device_profiles_request.py` |
| `CreateDeviceProfileResponse` | `amazon_iot_core/models/create_device_profile_response.py` |
| `CreateDeviceProfileErrorBody` | `amazon_iot_core/errors/create_device_profile_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.device_profiles.delete_device_profile

- **Route**: `DELETE /device-profiles/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_device_profile(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDeviceProfileErrorBody]`
- **Error**: `DeleteDeviceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDeviceProfileErrorBody` | `amazon_iot_core/errors/delete_device_profile_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.device_profiles.get_device_profile

- **Route**: `GET /device-profiles/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_device_profile(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetDeviceProfileResponse`
- **Returns (raw)**: `ApiResult[GetDeviceProfileResponse, GetDeviceProfileErrorBody]`
- **Error**: `GetDeviceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDeviceProfileResponse` | `amazon_iot_core/models/get_device_profile_response.py` |
| `GetDeviceProfileErrorBody` | `amazon_iot_core/errors/get_device_profile_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.device_profiles.list_device_profiles

- **Route**: `GET /device-profiles`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_device_profiles(*, next_token: str | None = None, max_results: int | None = None, device_profile_type: DeviceProfileTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `device_profile_type` — query `deviceProfileType`
- **Returns (parsed)**: `ListDeviceProfilesResponse`
- **Returns (raw)**: `ApiResult[ListDeviceProfilesResponse, ListDeviceProfilesErrorBody]`
- **Error**: `ListDeviceProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeviceProfileTypeOrStr` | `amazon_iot_core/models/enums/device_profile_type.py` |
| `ListDeviceProfilesResponse` | `amazon_iot_core/models/list_device_profiles_response.py` |
| `ListDeviceProfilesErrorBody` | `amazon_iot_core/errors/list_device_profiles_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

