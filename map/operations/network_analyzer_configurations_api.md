<!-- Generated file — do not edit; regenerated with the SDK. -->

# NetworkAnalyzerConfigurationsApi — operations

Accessor: `client.network_analyzer_configurations_api` · Source: `amazon_iot_core/apis/network_analyzer_configurations_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.network_analyzer_configurations_api.create_network_analyzer_configuration

- **Route**: `POST /network-analyzer-configurations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_network_analyzer_configuration(*, body: NetworkAnalyzerConfigurationsRequest | NetworkAnalyzerConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateNetworkAnalyzerConfigurationResponse`
- **Returns (raw)**: `ApiResult[CreateNetworkAnalyzerConfigurationResponse, CreateNetworkAnalyzerConfigurationErrorBody]`
- **Error**: `CreateNetworkAnalyzerConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkAnalyzerConfigurationsRequest` | `amazon_iot_core/models/network_analyzer_configurations_request.py` |
| `NetworkAnalyzerConfigurationsRequestDict` | `amazon_iot_core/models/network_analyzer_configurations_request.py` |
| `CreateNetworkAnalyzerConfigurationResponse` | `amazon_iot_core/models/create_network_analyzer_configuration_response.py` |
| `CreateNetworkAnalyzerConfigurationErrorBody` | `amazon_iot_core/errors/create_network_analyzer_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.network_analyzer_configurations_api.delete_network_analyzer_configuration

- **Route**: `DELETE /network-analyzer-configurations/{ConfigurationName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_network_analyzer_configuration(configuration_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configuration_name`
- **Params**: `configuration_name` — path `ConfigurationName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteNetworkAnalyzerConfigurationErrorBody]`
- **Error**: `DeleteNetworkAnalyzerConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteNetworkAnalyzerConfigurationErrorBody` | `amazon_iot_core/errors/delete_network_analyzer_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.network_analyzer_configurations_api.get_network_analyzer_configuration

- **Route**: `GET /network-analyzer-configurations/{ConfigurationName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_network_analyzer_configuration(configuration_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configuration_name`
- **Params**: `configuration_name` — path `ConfigurationName`
- **Returns (parsed)**: `GetNetworkAnalyzerConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetNetworkAnalyzerConfigurationResponse, GetNetworkAnalyzerConfigurationErrorBody]`
- **Error**: `GetNetworkAnalyzerConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetNetworkAnalyzerConfigurationResponse` | `amazon_iot_core/models/get_network_analyzer_configuration_response.py` |
| `GetNetworkAnalyzerConfigurationErrorBody` | `amazon_iot_core/errors/get_network_analyzer_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.network_analyzer_configurations_api.list_network_analyzer_configurations

- **Route**: `GET /network-analyzer-configurations`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_network_analyzer_configurations(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListNetworkAnalyzerConfigurationsResponse`
- **Returns (raw)**: `ApiResult[ListNetworkAnalyzerConfigurationsResponse, ListNetworkAnalyzerConfigurationsErrorBody]`
- **Error**: `ListNetworkAnalyzerConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListNetworkAnalyzerConfigurationsResponse` | `amazon_iot_core/models/list_network_analyzer_configurations_response.py` |
| `ListNetworkAnalyzerConfigurationsErrorBody` | `amazon_iot_core/errors/list_network_analyzer_configurations_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.network_analyzer_configurations_api.update_network_analyzer_configuration

- **Route**: `PATCH /network-analyzer-configurations/{ConfigurationName}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_network_analyzer_configuration(configuration_name: str, *, body: NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration | NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `configuration_name`
- **Params**: `configuration_name` — path `ConfigurationName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateNetworkAnalyzerConfigurationErrorBody]`
- **Error**: `UpdateNetworkAnalyzerConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration` | `amazon_iot_core/models/network_analyzer_configurations_request_update_network_analyzer_configuration.py` |
| `NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict` | `amazon_iot_core/models/network_analyzer_configurations_request_update_network_analyzer_configuration.py` |
| `UpdateNetworkAnalyzerConfigurationErrorBody` | `amazon_iot_core/errors/update_network_analyzer_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

