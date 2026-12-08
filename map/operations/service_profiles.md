<!-- Generated file — do not edit; regenerated with the SDK. -->

# ServiceProfiles — operations

Accessor: `client.service_profiles` · Source: `amazon_iot_core/apis/service_profiles.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.service_profiles.create_service_profile

- **Route**: `POST /service-profiles`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_service_profile(*, body: ServiceProfilesRequest | ServiceProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateServiceProfileResponse`
- **Returns (raw)**: `ApiResult[CreateServiceProfileResponse, CreateServiceProfileErrorBody]`
- **Error**: `CreateServiceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceProfilesRequest` | `amazon_iot_core/models/service_profiles_request.py` |
| `ServiceProfilesRequestDict` | `amazon_iot_core/models/service_profiles_request.py` |
| `CreateServiceProfileResponse` | `amazon_iot_core/models/create_service_profile_response.py` |
| `CreateServiceProfileErrorBody` | `amazon_iot_core/errors/create_service_profile_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.service_profiles.delete_service_profile

- **Route**: `DELETE /service-profiles/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_service_profile(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteServiceProfileErrorBody]`
- **Error**: `DeleteServiceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteServiceProfileErrorBody` | `amazon_iot_core/errors/delete_service_profile_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.service_profiles.get_service_profile

- **Route**: `GET /service-profiles/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_service_profile(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetServiceProfileResponse`
- **Returns (raw)**: `ApiResult[GetServiceProfileResponse, GetServiceProfileErrorBody]`
- **Error**: `GetServiceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetServiceProfileResponse` | `amazon_iot_core/models/get_service_profile_response.py` |
| `GetServiceProfileErrorBody` | `amazon_iot_core/errors/get_service_profile_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.service_profiles.list_service_profiles

- **Route**: `GET /service-profiles`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_service_profiles(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListServiceProfilesResponse`
- **Returns (raw)**: `ApiResult[ListServiceProfilesResponse, ListServiceProfilesErrorBody]`
- **Error**: `ListServiceProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListServiceProfilesResponse` | `amazon_iot_core/models/list_service_profiles_response.py` |
| `ListServiceProfilesErrorBody` | `amazon_iot_core/errors/list_service_profiles_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

