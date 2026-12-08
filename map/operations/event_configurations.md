<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventConfigurations — operations

Accessor: `client.event_configurations` · Source: `amazon_iot_core/apis/event_configurations.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_configurations.describe_event_configurations

- **Route**: `GET /event-configurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_event_configurations(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DescribeEventConfigurationsResponse`
- **Returns (raw)**: `ApiResult[DescribeEventConfigurationsResponse, DescribeEventConfigurationsErrorBody]`
- **Error**: `DescribeEventConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeEventConfigurationsResponse` | `amazon_iot_core/models/describe_event_configurations_response.py` |
| `DescribeEventConfigurationsErrorBody` | `amazon_iot_core/errors/describe_event_configurations_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.event_configurations.get_resource_event_configuration

- **Route**: `GET /event-configurations/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_resource_event_configuration(identifier: str, identifier_type: IdentifierTypeOrStr, *, partner_type: PartnerTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `identifier_type`
- **Params**: `identifier` — path `Identifier` · `identifier_type` — query `identifierType` · `partner_type` — query `partnerType`
- **Returns (parsed)**: `GetResourceEventConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetResourceEventConfigurationResponse, GetResourceEventConfigurationErrorBody]`
- **Error**: `GetResourceEventConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentifierTypeOrStr` | `amazon_iot_core/models/enums/identifier_type.py` |
| `PartnerTypeOrStr` | `amazon_iot_core/models/enums/partner_type.py` |
| `GetResourceEventConfigurationResponse` | `amazon_iot_core/models/get_resource_event_configuration_response.py` |
| `GetResourceEventConfigurationErrorBody` | `amazon_iot_core/errors/get_resource_event_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.event_configurations.update_event_configurations

- **Route**: `PATCH /event-configurations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_event_configurations(*, body: EventConfigurationsRequest | EventConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateEventConfigurationsErrorBody]`
- **Error**: `UpdateEventConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventConfigurationsRequest` | `amazon_iot_core/models/event_configurations_request.py` |
| `EventConfigurationsRequestDict` | `amazon_iot_core/models/event_configurations_request.py` |
| `UpdateEventConfigurationsErrorBody` | `amazon_iot_core/errors/update_event_configurations_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.event_configurations.update_resource_event_configuration

- **Route**: `PATCH /event-configurations/{Identifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_resource_event_configuration(identifier: str, identifier_type: IdentifierTypeOrStr, *, partner_type: PartnerTypeOrStr | None = None, body: GetResourceEventConfigurationResponse | GetResourceEventConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`, `identifier_type`
- **Params**: `identifier` — path `Identifier` · `identifier_type` — query `identifierType` · `partner_type` — query `partnerType` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateResourceEventConfigurationErrorBody]`
- **Error**: `UpdateResourceEventConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentifierTypeOrStr` | `amazon_iot_core/models/enums/identifier_type.py` |
| `PartnerTypeOrStr` | `amazon_iot_core/models/enums/partner_type.py` |
| `GetResourceEventConfigurationResponse` | `amazon_iot_core/models/get_resource_event_configuration_response.py` |
| `GetResourceEventConfigurationResponseDict` | `amazon_iot_core/models/get_resource_event_configuration_response.py` |
| `UpdateResourceEventConfigurationErrorBody` | `amazon_iot_core/errors/update_resource_event_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

