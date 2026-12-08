<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_iot_core/apis/operations.py` · 52 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.associate_multicast_group_with_fuota_task2

- **Route**: `PUT /fuota-tasks/{Id}/multicast-group`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_multicast_group_with_fuota_task2(id_: str, *, body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateMulticastGroupWithFuotaTask2ErrorBody]`
- **Error**: `AssociateMulticastGroupWithFuotaTask2ErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FuotaTasksMulticastGroupRequest` | `amazon_iot_core/models/fuota_tasks_multicast_group_request.py` |
| `FuotaTasksMulticastGroupRequestDict` | `amazon_iot_core/models/fuota_tasks_multicast_group_request.py` |
| `AssociateMulticastGroupWithFuotaTask2ErrorBody` | `amazon_iot_core/errors/associate_multicast_group_with_fuota_task2_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.associate_sbom_with_package_version

- **Route**: `PUT /packages/{packageName}/versions/{versionName}/sbom`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_sbom_with_package_version(package_name: str, version_name: str, *, client_token: str | None = None, body: PackagesVersionsSbomRequest | PackagesVersionsSbomRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`, `version_name`
- **Params**: `package_name` — path `packageName` · `version_name` — path `versionName` · `client_token` — query `clientToken` · `body` — JSON body
- **Returns (parsed)**: `AssociateSbomWithPackageVersionResponse`
- **Returns (raw)**: `ApiResult[AssociateSbomWithPackageVersionResponse, AssociateSbomWithPackageVersionErrorBody]`
- **Error**: `AssociateSbomWithPackageVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesVersionsSbomRequest` | `amazon_iot_core/models/packages_versions_sbom_request.py` |
| `PackagesVersionsSbomRequestDict` | `amazon_iot_core/models/packages_versions_sbom_request.py` |
| `AssociateSbomWithPackageVersionResponse` | `amazon_iot_core/models/associate_sbom_with_package_version_response.py` |
| `AssociateSbomWithPackageVersionErrorBody` | `amazon_iot_core/errors/associate_sbom_with_package_version_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iot_core/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.operations.associate_wireless_device_with_fuota_task

- **Route**: `PUT /fuota-tasks/{Id}/wireless-device`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_wireless_device_with_fuota_task(id_: str, *, body: FuotaTasksWirelessDeviceRequest | FuotaTasksWirelessDeviceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateWirelessDeviceWithFuotaTaskErrorBody]`
- **Error**: `AssociateWirelessDeviceWithFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FuotaTasksWirelessDeviceRequest` | `amazon_iot_core/models/fuota_tasks_wireless_device_request.py` |
| `FuotaTasksWirelessDeviceRequestDict` | `amazon_iot_core/models/fuota_tasks_wireless_device_request.py` |
| `AssociateWirelessDeviceWithFuotaTaskErrorBody` | `amazon_iot_core/errors/associate_wireless_device_with_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.associate_wireless_device_with_multicast_group

- **Route**: `PUT /multicast-groups/{Id}/wireless-device`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_wireless_device_with_multicast_group(id_: str, *, body: MulticastGroupsWirelessDeviceRequest | MulticastGroupsWirelessDeviceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateWirelessDeviceWithMulticastGroupErrorBody]`
- **Error**: `AssociateWirelessDeviceWithMulticastGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MulticastGroupsWirelessDeviceRequest` | `amazon_iot_core/models/multicast_groups_wireless_device_request.py` |
| `MulticastGroupsWirelessDeviceRequestDict` | `amazon_iot_core/models/multicast_groups_wireless_device_request.py` |
| `AssociateWirelessDeviceWithMulticastGroupErrorBody` | `amazon_iot_core/errors/associate_wireless_device_with_multicast_group_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.close_tunnel

- **Route**: `POST /#CloseTunnel`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def close_tunnel(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CloseTunnelErrorBody]`
- **Error**: `CloseTunnelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_iot_core/models/enums/x_amz_target.py` |
| `CloseTunnelErrorBody` | `amazon_iot_core/errors/close_tunnel_error.py` |

### client.operations.delete_connection

- **Route**: `DELETE /connections/{clientId}`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def delete_connection(client_id: str, *, clean_session: bool | None = None, prevent_will_message: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_id`
- **Params**: `client_id` — path `clientId` · `clean_session` — query `cleanSession` · `prevent_will_message` — query `preventWillMessage`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteConnectionErrorBody]`
- **Error**: `DeleteConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ForbiddenException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectionErrorBody` | `amazon_iot_core/errors/delete_connection_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ForbiddenException` | `amazon_iot_core/models/forbidden_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.operations.delete_v2_logging_level

- **Route**: `DELETE /v2LoggingLevel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_v2_logging_level(target_type: TargetTypeVariantQipmwbOrStr, target_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `target_type`, `target_name`
- **Params**: `target_type` — query `targetType` · `target_name` — query `targetName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteV2LoggingLevelErrorBody]`
- **Error**: `DeleteV2LoggingLevelErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TargetTypeVariantQipmwbOrStr` | `amazon_iot_core/models/enums/target_type_variant_qipmwb.py` |
| `DeleteV2LoggingLevelErrorBody` | `amazon_iot_core/errors/delete_v2_logging_level_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.deregister_wireless_device

- **Route**: `PATCH /wireless-devices/{Identifier}/deregister`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def deregister_wireless_device(identifier: str, *, wireless_device_type: WirelessDeviceTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path `Identifier` · `wireless_device_type` — query `WirelessDeviceType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeregisterWirelessDeviceErrorBody]`
- **Error**: `DeregisterWirelessDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDeviceTypeOrStr` | `amazon_iot_core/models/enums/wireless_device_type.py` |
| `DeregisterWirelessDeviceErrorBody` | `amazon_iot_core/errors/deregister_wireless_device_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.describe_encryption_configuration

- **Route**: `GET /encryption-configuration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_encryption_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DescribeEncryptionConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeEncryptionConfigurationResponse, DescribeEncryptionConfigurationErrorBody]`
- **Error**: `DescribeEncryptionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeEncryptionConfigurationResponse` | `amazon_iot_core/models/describe_encryption_configuration_response.py` |
| `DescribeEncryptionConfigurationErrorBody` | `amazon_iot_core/errors/describe_encryption_configuration_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.describe_tunnel

- **Route**: `POST /#DescribeTunnel`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def describe_tunnel(x_amz_target: XAmzTargetDescribeTunnelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTunnelErrorBody]`
- **Error**: `DescribeTunnelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTunnelOrStr` | `amazon_iot_core/models/enums/x_amz_target_describe_tunnel.py` |
| `DescribeTunnelErrorBody` | `amazon_iot_core/errors/describe_tunnel_error.py` |

### client.operations.disassociate_sbom_from_package_version

- **Route**: `DELETE /packages/{packageName}/versions/{versionName}/sbom`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_sbom_from_package_version(package_name: str, version_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`, `version_name`
- **Params**: `package_name` — path `packageName` · `version_name` — path `versionName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateSbomFromPackageVersionErrorBody]`
- **Error**: `DisassociateSbomFromPackageVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateSbomFromPackageVersionErrorBody` | `amazon_iot_core/errors/disassociate_sbom_from_package_version_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.operations.get_connection

- **Route**: `GET /connections/{clientId}`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_connection(client_id: str, *, include_socket_information: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_id`
- **Params**: `client_id` — path `clientId` · `include_socket_information` — query `includeSocketInformation`
- **Returns (parsed)**: `GetConnectionResponse`
- **Returns (raw)**: `ApiResult[GetConnectionResponse, GetConnectionErrorBody]`
- **Error**: `GetConnectionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ForbiddenException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectionResponse` | `amazon_iot_core/models/get_connection_response.py` |
| `GetConnectionErrorBody` | `amazon_iot_core/errors/get_connection_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ForbiddenException` | `amazon_iot_core/models/forbidden_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.operations.get_event_configuration_by_resource_types

- **Route**: `GET /event-configurations-resource-types`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_event_configuration_by_resource_types(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetEventConfigurationByResourceTypesResponse`
- **Returns (raw)**: `ApiResult[GetEventConfigurationByResourceTypesResponse, GetEventConfigurationByResourceTypesErrorBody]`
- **Error**: `GetEventConfigurationByResourceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEventConfigurationByResourceTypesResponse` | `amazon_iot_core/models/get_event_configuration_by_resource_types_response.py` |
| `GetEventConfigurationByResourceTypesErrorBody` | `amazon_iot_core/errors/get_event_configuration_by_resource_types_error.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.get_metric_configuration

- **Route**: `GET /metric-configuration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_metric_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetMetricConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetMetricConfigurationResponse, GetMetricConfigurationErrorBody]`
- **Error**: `GetMetricConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMetricConfigurationResponse` | `amazon_iot_core/models/get_metric_configuration_response.py` |
| `GetMetricConfigurationErrorBody` | `amazon_iot_core/errors/get_metric_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.get_metrics

- **Route**: `POST /metrics`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_metrics(*, body: MetricsRequest | MetricsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetMetricsResponse`
- **Returns (raw)**: `ApiResult[GetMetricsResponse, GetMetricsErrorBody]`
- **Error**: `GetMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetricsRequest` | `amazon_iot_core/models/metrics_request.py` |
| `MetricsRequestDict` | `amazon_iot_core/models/metrics_request.py` |
| `GetMetricsResponse` | `amazon_iot_core/models/get_metrics_response.py` |
| `GetMetricsErrorBody` | `amazon_iot_core/errors/get_metrics_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.get_package_configuration

- **Route**: `GET /package-configuration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_package_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetPackageConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetPackageConfigurationResponse, GetPackageConfigurationErrorBody]`
- **Error**: `GetPackageConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPackageConfigurationResponse` | `amazon_iot_core/models/get_package_configuration_response.py` |
| `GetPackageConfigurationErrorBody` | `amazon_iot_core/errors/get_package_configuration_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.operations.get_position

- **Route**: `GET /positions/{ResourceIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_position(resource_identifier: str, resource_type: ResourceTypeAwsIoTOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_identifier`, `resource_type`
- **Params**: `resource_identifier` — path `ResourceIdentifier` · `resource_type` — query `resourceType`
- **Returns (parsed)**: `GetPositionResponse`
- **Returns (raw)**: `ApiResult[GetPositionResponse, GetPositionErrorBody]`
- **Error**: `GetPositionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeAwsIoTOperationsApiOrStr` | `amazon_iot_core/models/enums/resource_type_aws_io_t_operations_api.py` |
| `GetPositionResponse` | `amazon_iot_core/models/get_position_response.py` |
| `GetPositionErrorBody` | `amazon_iot_core/errors/get_position_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.get_position_estimate

- **Route**: `POST /position-estimate`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_position_estimate(*, body: PositionEstimateRequest | PositionEstimateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetPositionEstimateResponse`
- **Returns (raw)**: `ApiResult[GetPositionEstimateResponse, GetPositionEstimateErrorBody]`
- **Error**: `GetPositionEstimateErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PositionEstimateRequest` | `amazon_iot_core/models/position_estimate_request.py` |
| `PositionEstimateRequestDict` | `amazon_iot_core/models/position_estimate_request.py` |
| `GetPositionEstimateResponse` | `amazon_iot_core/models/get_position_estimate_response.py` |
| `GetPositionEstimateErrorBody` | `amazon_iot_core/errors/get_position_estimate_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.get_resource_position

- **Route**: `GET /resource-positions/{ResourceIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_resource_position(resource_identifier: str, resource_type: ResourceTypeAwsIoTOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_identifier`, `resource_type`
- **Params**: `resource_identifier` — path `ResourceIdentifier` · `resource_type` — query `resourceType`
- **Returns (parsed)**: `GetResourcePositionResponse`
- **Returns (raw)**: `ApiResult[GetResourcePositionResponse, GetResourcePositionErrorBody]`
- **Error**: `GetResourcePositionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeAwsIoTOperationsApiOrStr` | `amazon_iot_core/models/enums/resource_type_aws_io_t_operations_api.py` |
| `GetResourcePositionResponse` | `amazon_iot_core/models/get_resource_position_response.py` |
| `GetResourcePositionErrorBody` | `amazon_iot_core/errors/get_resource_position_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.get_retained_message

- **Route**: `GET /retainedMessage/{topic}`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_retained_message(topic: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `topic`
- **Params**: `topic` — path
- **Returns (parsed)**: `GetRetainedMessageResponse`
- **Returns (raw)**: `ApiResult[GetRetainedMessageResponse, GetRetainedMessageErrorBody]`
- **Error**: `GetRetainedMessageErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `MethodNotAllowedException` [405] · `ThrottlingException` [429] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRetainedMessageResponse` | `amazon_iot_core/models/get_retained_message_response.py` |
| `GetRetainedMessageErrorBody` | `amazon_iot_core/errors/get_retained_message_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `MethodNotAllowedException` | `amazon_iot_core/models/method_not_allowed_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.get_service_endpoint

- **Route**: `GET /service-endpoint`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_service_endpoint(*, service_type: ServiceTypeGetServiceEndpointOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `service_type` — query `serviceType`
- **Returns (parsed)**: `GetServiceEndpointResponse`
- **Returns (raw)**: `ApiResult[GetServiceEndpointResponse, GetServiceEndpointErrorBody]`
- **Error**: `GetServiceEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ServiceTypeGetServiceEndpointOrStr` | `amazon_iot_core/models/enums/service_type_get_service_endpoint.py` |
| `GetServiceEndpointResponse` | `amazon_iot_core/models/get_service_endpoint_response.py` |
| `GetServiceEndpointErrorBody` | `amazon_iot_core/errors/get_service_endpoint_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.get_suite_run_report

- **Route**: `GET /suiteDefinitions/{suiteDefinitionId}/suiteRuns/{suiteRunId}/report`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def get_suite_run_report(suite_definition_id: str, suite_run_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `suite_definition_id`, `suite_run_id`
- **Params**: `suite_definition_id` — path `suiteDefinitionId` · `suite_run_id` — path `suiteRunId`
- **Returns (parsed)**: `GetSuiteRunReportResponse`
- **Returns (raw)**: `ApiResult[GetSuiteRunReportResponse, GetSuiteRunReportErrorBody]`
- **Error**: `GetSuiteRunReportErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorResourceNotFoundException` [404] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSuiteRunReportResponse` | `amazon_iot_core/models/get_suite_run_report_response.py` |
| `GetSuiteRunReportErrorBody` | `amazon_iot_core/errors/get_suite_run_report_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorResourceNotFoundException` | `amazon_iot_core/models/api_iotdeviceadvisor_resource_not_found_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.operations.get_thing_connectivity_data

- **Route**: `POST /things/{thingName}/connectivity-data`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_thing_connectivity_data(thing_name: str, *, body: ThingsConnectivityDataRequest | ThingsConnectivityDataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `body` — JSON body
- **Returns (parsed)**: `GetThingConnectivityDataResponse`
- **Returns (raw)**: `ApiResult[GetThingConnectivityDataResponse, GetThingConnectivityDataErrorBody]`
- **Error**: `GetThingConnectivityDataErrorBody` — **Case A (typed)**
- **Error arms**: `IndexNotReadyException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsConnectivityDataRequest` | `amazon_iot_core/models/things_connectivity_data_request.py` |
| `ThingsConnectivityDataRequestDict` | `amazon_iot_core/models/things_connectivity_data_request.py` |
| `GetThingConnectivityDataResponse` | `amazon_iot_core/models/get_thing_connectivity_data_response.py` |
| `GetThingConnectivityDataErrorBody` | `amazon_iot_core/errors/get_thing_connectivity_data_error.py` |
| `IndexNotReadyException` | `amazon_iot_core/models/index_not_ready_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.get_v2_logging_options

- **Route**: `GET /v2LoggingOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_v2_logging_options(*, verbose: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `verbose` — query
- **Returns (parsed)**: `GetV2LoggingOptionsResponse`
- **Returns (raw)**: `ApiResult[GetV2LoggingOptionsResponse, GetV2LoggingOptionsErrorBody]`
- **Error**: `GetV2LoggingOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `NotConfiguredException` [404] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetV2LoggingOptionsResponse` | `amazon_iot_core/models/get_v2_logging_options_response.py` |
| `GetV2LoggingOptionsErrorBody` | `amazon_iot_core/errors/get_v2_logging_options_error.py` |
| `NotConfiguredException` | `amazon_iot_core/models/not_configured_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.get_wireless_device_statistics

- **Route**: `GET /wireless-devices/{WirelessDeviceId}/statistics`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_wireless_device_statistics(wireless_device_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `wireless_device_id`
- **Params**: `wireless_device_id` — path `WirelessDeviceId`
- **Returns (parsed)**: `GetWirelessDeviceStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetWirelessDeviceStatisticsResponse, GetWirelessDeviceStatisticsErrorBody]`
- **Error**: `GetWirelessDeviceStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWirelessDeviceStatisticsResponse` | `amazon_iot_core/models/get_wireless_device_statistics_response.py` |
| `GetWirelessDeviceStatisticsErrorBody` | `amazon_iot_core/errors/get_wireless_device_statistics_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.get_wireless_gateway_firmware_information

- **Route**: `GET /wireless-gateways/{Id}/firmware-information`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_wireless_gateway_firmware_information(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetWirelessGatewayFirmwareInformationResponse`
- **Returns (raw)**: `ApiResult[GetWirelessGatewayFirmwareInformationResponse, GetWirelessGatewayFirmwareInformationErrorBody]`
- **Error**: `GetWirelessGatewayFirmwareInformationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWirelessGatewayFirmwareInformationResponse` | `amazon_iot_core/models/get_wireless_gateway_firmware_information_response.py` |
| `GetWirelessGatewayFirmwareInformationErrorBody` | `amazon_iot_core/errors/get_wireless_gateway_firmware_information_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.get_wireless_gateway_statistics

- **Route**: `GET /wireless-gateways/{WirelessGatewayId}/statistics`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_wireless_gateway_statistics(wireless_gateway_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `wireless_gateway_id`
- **Params**: `wireless_gateway_id` — path `WirelessGatewayId`
- **Returns (parsed)**: `GetWirelessGatewayStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetWirelessGatewayStatisticsResponse, GetWirelessGatewayStatisticsErrorBody]`
- **Error**: `GetWirelessGatewayStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWirelessGatewayStatisticsResponse` | `amazon_iot_core/models/get_wireless_gateway_statistics_response.py` |
| `GetWirelessGatewayStatisticsErrorBody` | `amazon_iot_core/errors/get_wireless_gateway_statistics_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.list_named_shadows_for_thing

- **Route**: `GET /api/things/shadow/ListNamedShadowsForThing/{thingName}`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_named_shadows_for_thing(thing_name: str, *, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `next_token` — query `nextToken` · `page_size` — query `pageSize`
- **Returns (parsed)**: `ListNamedShadowsForThingResponse`
- **Returns (raw)**: `ApiResult[ListNamedShadowsForThingResponse, ListNamedShadowsForThingErrorBody]`
- **Error**: `ListNamedShadowsForThingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `MethodNotAllowedException` [405] · `ThrottlingException` [429] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListNamedShadowsForThingResponse` | `amazon_iot_core/models/list_named_shadows_for_thing_response.py` |
| `ListNamedShadowsForThingErrorBody` | `amazon_iot_core/errors/list_named_shadows_for_thing_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `MethodNotAllowedException` | `amazon_iot_core/models/method_not_allowed_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.list_retained_messages

- **Route**: `GET /retainedMessage`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_retained_messages(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListRetainedMessagesResponse`
- **Returns (raw)**: `ApiResult[ListRetainedMessagesResponse, ListRetainedMessagesErrorBody]`
- **Error**: `ListRetainedMessagesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `MethodNotAllowedException` [405] · `ThrottlingException` [429] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRetainedMessagesResponse` | `amazon_iot_core/models/list_retained_messages_response.py` |
| `ListRetainedMessagesErrorBody` | `amazon_iot_core/errors/list_retained_messages_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `MethodNotAllowedException` | `amazon_iot_core/models/method_not_allowed_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.list_sbom_validation_results

- **Route**: `GET /packages/{packageName}/versions/{versionName}/sbom-validation-results`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_sbom_validation_results(package_name: str, version_name: str, *, validation_result: ValidationResultListSbomValidationResultsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`, `version_name`
- **Params**: `package_name` — path `packageName` · `version_name` — path `versionName` · `validation_result` — query `validationResult` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSbomValidationResultsResponse`
- **Returns (raw)**: `ApiResult[ListSbomValidationResultsResponse, ListSbomValidationResultsErrorBody]`
- **Error**: `ListSbomValidationResultsErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ValidationResultListSbomValidationResultsOrStr` | `amazon_iot_core/models/enums/validation_result_list_sbom_validation_results.py` |
| `ListSbomValidationResultsResponse` | `amazon_iot_core/models/list_sbom_validation_results_response.py` |
| `ListSbomValidationResultsErrorBody` | `amazon_iot_core/errors/list_sbom_validation_results_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.operations.list_subscriptions

- **Route**: `GET /connections/{clientId}/subscriptions`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def list_subscriptions(client_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_id`
- **Params**: `client_id` — path `clientId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListSubscriptionsResponse`
- **Returns (raw)**: `ApiResult[ListSubscriptionsResponse, ListSubscriptionsErrorBody]`
- **Error**: `ListSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ForbiddenException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSubscriptionsResponse` | `amazon_iot_core/models/list_subscriptions_response.py` |
| `ListSubscriptionsErrorBody` | `amazon_iot_core/errors/list_subscriptions_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ForbiddenException` | `amazon_iot_core/models/forbidden_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.operations.list_thing_principals_v2

- **Route**: `GET /things/{thingName}/principals-v2`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_thing_principals_v2(thing_name: str, *, next_token: str | None = None, max_results: int | None = None, thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `thing_principal_type` — query `thingPrincipalType`
- **Returns (parsed)**: `ListThingPrincipalsV2Response`
- **Returns (raw)**: `ApiResult[ListThingPrincipalsV2Response, ListThingPrincipalsV2ErrorBody]`
- **Error**: `ListThingPrincipalsV2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingPrincipalTypeListThingPrincipalsV2OrStr` | `amazon_iot_core/models/enums/thing_principal_type_list_thing_principals_v2.py` |
| `ListThingPrincipalsV2Response` | `amazon_iot_core/models/list_thing_principals_v2_response.py` |
| `ListThingPrincipalsV2ErrorBody` | `amazon_iot_core/errors/list_thing_principals_v2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.list_tunnels

- **Route**: `POST /#ListTunnels`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_tunnels(x_amz_target: XAmzTargetListTunnelsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetListTunnelsOrStr` | `amazon_iot_core/models/enums/x_amz_target_list_tunnels.py` |

### client.operations.list_v2_logging_levels

- **Route**: `GET /v2LoggingLevel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_v2_logging_levels(*, target_type: TargetTypeVariantQipmwbOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `target_type` — query `targetType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListV2LoggingLevelsResponse`
- **Returns (raw)**: `ApiResult[ListV2LoggingLevelsResponse, ListV2LoggingLevelsErrorBody]`
- **Error**: `ListV2LoggingLevelsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `NotConfiguredException` [404] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TargetTypeVariantQipmwbOrStr` | `amazon_iot_core/models/enums/target_type_variant_qipmwb.py` |
| `ListV2LoggingLevelsResponse` | `amazon_iot_core/models/list_v2_logging_levels_response.py` |
| `ListV2LoggingLevelsErrorBody` | `amazon_iot_core/errors/list_v2_logging_levels_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `NotConfiguredException` | `amazon_iot_core/models/not_configured_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.list_wireless_device_import_tasks

- **Route**: `GET /wireless_device_import_tasks`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_wireless_device_import_tasks(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListWirelessDeviceImportTasksResponse`
- **Returns (raw)**: `ApiResult[ListWirelessDeviceImportTasksResponse, ListWirelessDeviceImportTasksErrorBody]`
- **Error**: `ListWirelessDeviceImportTasksErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListWirelessDeviceImportTasksResponse` | `amazon_iot_core/models/list_wireless_device_import_tasks_response.py` |
| `ListWirelessDeviceImportTasksErrorBody` | `amazon_iot_core/errors/list_wireless_device_import_tasks_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.open_tunnel

- **Route**: `POST /#OpenTunnel`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def open_tunnel(x_amz_target: XAmzTargetOpenTunnelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, OpenTunnelErrorBody]`
- **Error**: `OpenTunnelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOpenTunnelOrStr` | `amazon_iot_core/models/enums/x_amz_target_open_tunnel.py` |
| `OpenTunnelErrorBody` | `amazon_iot_core/errors/open_tunnel_error.py` |

### client.operations.publish

- **Route**: `POST /topics/{topic}`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def publish(topic: str, *, qos: int | None = None, retain: bool | None = None, content_type_query: str | None = None, response_topic: str | None = None, message_expiry: int | None = None, x_amz_mqtt5_user_properties: str | None = None, x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None, x_amz_mqtt5_correlation_data: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `topic`
- **Params**: `topic` — path · `qos` — query · `retain` — query · `content_type_query` — query `contentType` · `response_topic` — query `responseTopic` · `message_expiry` — query `messageExpiry` · `x_amz_mqtt5_user_properties` — header `x-amz-mqtt5-user-properties` · `x_amz_mqtt5_payload_format_indicator` — header `x-amz-mqtt5-payload-format-indicator` · `x_amz_mqtt5_correlation_data` — header `x-amz-mqtt5-correlation-data` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, PublishErrorBody]`
- **Error**: `PublishErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `MethodNotAllowedException` [405] · `ThrottlingException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzMqtt5PayloadFormatIndicatorOrStr` | `amazon_iot_core/models/enums/x_amz_mqtt5_payload_format_indicator.py` |
| `PublishErrorBody` | `amazon_iot_core/errors/publish_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `MethodNotAllowedException` | `amazon_iot_core/models/method_not_allowed_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.operations.rotate_tunnel_access_token

- **Route**: `POST /#RotateTunnelAccessToken`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def rotate_tunnel_access_token(x_amz_target: XAmzTargetRotateTunnelAccessTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RotateTunnelAccessTokenErrorBody]`
- **Error**: `RotateTunnelAccessTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRotateTunnelAccessTokenOrStr` | `amazon_iot_core/models/enums/x_amz_target_rotate_tunnel_access_token.py` |
| `RotateTunnelAccessTokenErrorBody` | `amazon_iot_core/errors/rotate_tunnel_access_token_error.py` |

### client.operations.send_direct_message

- **Route**: `POST /connections/{clientId}/messages`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def send_direct_message(client_id: str, topic: str, *, content_type_query: str | None = None, response_topic: str | None = None, confirmation: bool | None = None, timeout: int | None = None, x_amz_mqtt5_user_properties: str | None = None, x_amz_mqtt5_payload_format_indicator: XAmzMqtt5PayloadFormatIndicatorOrStr | None = None, x_amz_mqtt5_correlation_data: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `client_id`, `topic`
- **Params**: `client_id` — path `clientId` · `topic` — query · `content_type_query` — query `contentType` · `response_topic` — query `responseTopic` · `confirmation` — query · `timeout` — query · `x_amz_mqtt5_user_properties` — header `x-amz-mqtt5-user-properties` · `x_amz_mqtt5_payload_format_indicator` — header `x-amz-mqtt5-payload-format-indicator` · `x_amz_mqtt5_correlation_data` — header `x-amz-mqtt5-correlation-data` · `body` — JSON body
- **Returns (parsed)**: `SendDirectMessageResponse`
- **Returns (raw)**: `ApiResult[SendDirectMessageResponse, SendDirectMessageErrorBody]`
- **Error**: `SendDirectMessageErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ForbiddenException` [403] · `ResourceNotFoundException` [404] · `RequestEntityTooLargeException` [413] · `ThrottlingException` [429] · `InternalFailureException` [500] · `GatewayTimeoutException` [504] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzMqtt5PayloadFormatIndicatorOrStr` | `amazon_iot_core/models/enums/x_amz_mqtt5_payload_format_indicator.py` |
| `SendDirectMessageResponse` | `amazon_iot_core/models/send_direct_message_response.py` |
| `SendDirectMessageErrorBody` | `amazon_iot_core/errors/send_direct_message_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ForbiddenException` | `amazon_iot_core/models/forbidden_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `RequestEntityTooLargeException` | `amazon_iot_core/models/request_entity_too_large_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `GatewayTimeoutException` | `amazon_iot_core/models/gateway_timeout_exception.py` |

### client.operations.set_v2_logging_level

- **Route**: `POST /v2LoggingLevel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_v2_logging_level(*, body: V2LoggingLevelRequest | V2LoggingLevelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, SetV2LoggingLevelErrorBody]`
- **Error**: `SetV2LoggingLevelErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `NotConfiguredException` [404] · `LimitExceededException` [410] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2LoggingLevelRequest` | `amazon_iot_core/models/v2_logging_level_request.py` |
| `V2LoggingLevelRequestDict` | `amazon_iot_core/models/v2_logging_level_request.py` |
| `SetV2LoggingLevelErrorBody` | `amazon_iot_core/errors/set_v2_logging_level_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `NotConfiguredException` | `amazon_iot_core/models/not_configured_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.set_v2_logging_options

- **Route**: `POST /v2LoggingOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_v2_logging_options(*, body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, SetV2LoggingOptionsErrorBody]`
- **Error**: `SetV2LoggingOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V2LoggingOptionsRequest` | `amazon_iot_core/models/v2_logging_options_request.py` |
| `V2LoggingOptionsRequestDict` | `amazon_iot_core/models/v2_logging_options_request.py` |
| `SetV2LoggingOptionsErrorBody` | `amazon_iot_core/errors/set_v2_logging_options_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.start_bulk_associate_wireless_device_with_multicast_group

- **Route**: `PATCH /multicast-groups/{Id}/bulk`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_bulk_associate_wireless_device_with_multicast_group(id_: str, *, body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartBulkAssociateWirelessDeviceWithMulticastGroupErrorBody]`
- **Error**: `StartBulkAssociateWirelessDeviceWithMulticastGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MulticastGroupsBulkRequest` | `amazon_iot_core/models/multicast_groups_bulk_request.py` |
| `MulticastGroupsBulkRequestDict` | `amazon_iot_core/models/multicast_groups_bulk_request.py` |
| `StartBulkAssociateWirelessDeviceWithMulticastGroupErrorBody` | `amazon_iot_core/errors/start_bulk_associate_wireless_device_with_multicast_group_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.start_bulk_disassociate_wireless_device_from_multicast_group

- **Route**: `POST /multicast-groups/{Id}/bulk`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_bulk_disassociate_wireless_device_from_multicast_group(id_: str, *, body: MulticastGroupsBulkRequest | MulticastGroupsBulkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartBulkDisassociateWirelessDeviceFromMulticastGroupErrorBody]`
- **Error**: `StartBulkDisassociateWirelessDeviceFromMulticastGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MulticastGroupsBulkRequest` | `amazon_iot_core/models/multicast_groups_bulk_request.py` |
| `MulticastGroupsBulkRequestDict` | `amazon_iot_core/models/multicast_groups_bulk_request.py` |
| `StartBulkDisassociateWirelessDeviceFromMulticastGroupErrorBody` | `amazon_iot_core/errors/start_bulk_disassociate_wireless_device_from_multicast_group_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.start_single_wireless_device_import_task

- **Route**: `POST /wireless_single_device_import_task`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_single_wireless_device_import_task(*, body: WirelessSingleDeviceImportTaskRequest | WirelessSingleDeviceImportTaskRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartSingleWirelessDeviceImportTaskResponse`
- **Returns (raw)**: `ApiResult[StartSingleWirelessDeviceImportTaskResponse, StartSingleWirelessDeviceImportTaskErrorBody]`
- **Error**: `StartSingleWirelessDeviceImportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessSingleDeviceImportTaskRequest` | `amazon_iot_core/models/wireless_single_device_import_task_request.py` |
| `WirelessSingleDeviceImportTaskRequestDict` | `amazon_iot_core/models/wireless_single_device_import_task_request.py` |
| `StartSingleWirelessDeviceImportTaskResponse` | `amazon_iot_core/models/start_single_wireless_device_import_task_response.py` |
| `StartSingleWirelessDeviceImportTaskErrorBody` | `amazon_iot_core/errors/start_single_wireless_device_import_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.stop_suite_run

- **Route**: `POST /suiteDefinitions/{suiteDefinitionId}/suiteRuns/{suiteRunId}/stop`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def stop_suite_run(suite_definition_id: str, suite_run_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `suite_definition_id`, `suite_run_id`
- **Params**: `suite_definition_id` — path `suiteDefinitionId` · `suite_run_id` — path `suiteRunId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopSuiteRunErrorBody]`
- **Error**: `StopSuiteRunErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorResourceNotFoundException` [404] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopSuiteRunErrorBody` | `amazon_iot_core/errors/stop_suite_run_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorResourceNotFoundException` | `amazon_iot_core/models/api_iotdeviceadvisor_resource_not_found_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.operations.test_wireless_device

- **Route**: `POST /wireless-devices/{Id}/test`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def test_wireless_device(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `TestWirelessDeviceResponse`
- **Returns (raw)**: `ApiResult[TestWirelessDeviceResponse, TestWirelessDeviceErrorBody]`
- **Error**: `TestWirelessDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TestWirelessDeviceResponse` | `amazon_iot_core/models/test_wireless_device_response.py` |
| `TestWirelessDeviceErrorBody` | `amazon_iot_core/errors/test_wireless_device_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.update_encryption_configuration

- **Route**: `PATCH /encryption-configuration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_encryption_configuration(*, body: EncryptionConfigurationRequest | EncryptionConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateEncryptionConfigurationErrorBody]`
- **Error**: `UpdateEncryptionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EncryptionConfigurationRequest` | `amazon_iot_core/models/encryption_configuration_request.py` |
| `EncryptionConfigurationRequestDict` | `amazon_iot_core/models/encryption_configuration_request.py` |
| `UpdateEncryptionConfigurationErrorBody` | `amazon_iot_core/errors/update_encryption_configuration_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.operations.update_event_configuration_by_resource_types

- **Route**: `PATCH /event-configurations-resource-types`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_event_configuration_by_resource_types(*, body: GetEventConfigurationByResourceTypesResponse | GetEventConfigurationByResourceTypesResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateEventConfigurationByResourceTypesErrorBody]`
- **Error**: `UpdateEventConfigurationByResourceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetEventConfigurationByResourceTypesResponse` | `amazon_iot_core/models/get_event_configuration_by_resource_types_response.py` |
| `GetEventConfigurationByResourceTypesResponseDict` | `amazon_iot_core/models/get_event_configuration_by_resource_types_response.py` |
| `UpdateEventConfigurationByResourceTypesErrorBody` | `amazon_iot_core/errors/update_event_configuration_by_resource_types_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.update_metric_configuration

- **Route**: `PUT /metric-configuration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_metric_configuration(*, body: GetMetricConfigurationResponse | GetMetricConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateMetricConfigurationErrorBody]`
- **Error**: `UpdateMetricConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMetricConfigurationResponse` | `amazon_iot_core/models/get_metric_configuration_response.py` |
| `GetMetricConfigurationResponseDict` | `amazon_iot_core/models/get_metric_configuration_response.py` |
| `UpdateMetricConfigurationErrorBody` | `amazon_iot_core/errors/update_metric_configuration_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.update_package_configuration

- **Route**: `PATCH /package-configuration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_package_configuration(*, client_token: str | None = None, body: GetPackageConfigurationResponse | GetPackageConfigurationResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `client_token` — query `clientToken` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdatePackageConfigurationErrorBody]`
- **Error**: `UpdatePackageConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPackageConfigurationResponse` | `amazon_iot_core/models/get_package_configuration_response.py` |
| `GetPackageConfigurationResponseDict` | `amazon_iot_core/models/get_package_configuration_response.py` |
| `UpdatePackageConfigurationErrorBody` | `amazon_iot_core/errors/update_package_configuration_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.operations.update_position

- **Route**: `PATCH /positions/{ResourceIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_position(resource_identifier: str, resource_type: ResourceTypeAwsIoTOperationsApiOrStr, *, body: PositionsRequest | PositionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_identifier`, `resource_type`
- **Params**: `resource_identifier` — path `ResourceIdentifier` · `resource_type` — query `resourceType` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdatePositionErrorBody]`
- **Error**: `UpdatePositionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeAwsIoTOperationsApiOrStr` | `amazon_iot_core/models/enums/resource_type_aws_io_t_operations_api.py` |
| `PositionsRequest` | `amazon_iot_core/models/positions_request.py` |
| `PositionsRequestDict` | `amazon_iot_core/models/positions_request.py` |
| `UpdatePositionErrorBody` | `amazon_iot_core/errors/update_position_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.operations.update_resource_position

- **Route**: `PATCH /resource-positions/{ResourceIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_resource_position(resource_identifier: str, resource_type: ResourceTypeAwsIoTOperationsApiOrStr, *, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_identifier`, `resource_type`
- **Params**: `resource_identifier` — path `ResourceIdentifier` · `resource_type` — query `resourceType` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateResourcePositionErrorBody]`
- **Error**: `UpdateResourcePositionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceTypeAwsIoTOperationsApiOrStr` | `amazon_iot_core/models/enums/resource_type_aws_io_t_operations_api.py` |
| `UpdateResourcePositionErrorBody` | `amazon_iot_core/errors/update_resource_position_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

