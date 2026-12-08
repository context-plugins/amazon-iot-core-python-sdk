<!-- Generated file — do not edit; regenerated with the SDK. -->

# PositionConfigurations — operations

Accessor: `client.position_configurations` · Source: `amazon_iot_core/apis/position_configurations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.position_configurations.get_position_configuration

- **Route**: `GET /position-configurations/{ResourceIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_position_configuration(resource_identifier: str, resource_type: ResourceTypeVariantUnjwsyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_identifier`, `resource_type`
- **Params**: `resource_identifier` — path `ResourceIdentifier` · `resource_type` — query `resourceType`
- **Returns (parsed)**: `GetPositionConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetPositionConfigurationResponse, GetPositionConfigurationErrorBody]`
- **Error**: `GetPositionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeVariantUnjwsyOrStr` | `amazon_iot_core/models/enums/resource_type_variant_unjwsy.py` |
| `GetPositionConfigurationResponse` | `amazon_iot_core/models/get_position_configuration_response.py` |
| `GetPositionConfigurationErrorBody` | `amazon_iot_core/errors/get_position_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.position_configurations.list_position_configurations

- **Route**: `GET /position-configurations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_position_configurations(*, resource_type: ResourceTypeVariantUnjwsyOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `resource_type` — query `resourceType` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPositionConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListPositionConfigurationsResponse, ListPositionConfigurationsErrorBody]`
- **Error**: `ListPositionConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeVariantUnjwsyOrStr` | `amazon_iot_core/models/enums/resource_type_variant_unjwsy.py` |
| `ListPositionConfigurationsResponse` | `amazon_iot_core/models/list_position_configurations_response.py` |
| `ListPositionConfigurationsErrorBody` | `amazon_iot_core/errors/list_position_configurations_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.position_configurations.put_position_configuration

- **Route**: `PUT /position-configurations/{ResourceIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_position_configuration(resource_identifier: str, resource_type: ResourceTypeVariantUnjwsyOrStr, *, body: PositionConfigurationsRequest | PositionConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_identifier`, `resource_type`
- **Params**: `resource_identifier` — path `ResourceIdentifier` · `resource_type` — query `resourceType` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutPositionConfigurationErrorBody]`
- **Error**: `PutPositionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeVariantUnjwsyOrStr` | `amazon_iot_core/models/enums/resource_type_variant_unjwsy.py` |
| `PositionConfigurationsRequest` | `amazon_iot_core/models/position_configurations_request.py` |
| `PositionConfigurationsRequestDict` | `amazon_iot_core/models/position_configurations_request.py` |
| `PutPositionConfigurationErrorBody` | `amazon_iot_core/errors/put_position_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

