<!-- Generated file — do not edit; regenerated with the SDK. -->

# Things — operations

Accessor: `client.things` · Source: `amazon_iot_core/apis/things.py` · 21 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.things.associate_wireless_device_with_thing

- **Route**: `PUT /wireless-devices/{Id}/thing`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_wireless_device_with_thing(id_: str, *, body: WirelessDevicesThingRequest | WirelessDevicesThingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateWirelessDeviceWithThingErrorBody]`
- **Error**: `AssociateWirelessDeviceWithThingErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessDevicesThingRequest` | `amazon_iot_core/models/wireless_devices_thing_request.py` |
| `WirelessDevicesThingRequestDict` | `amazon_iot_core/models/wireless_devices_thing_request.py` |
| `AssociateWirelessDeviceWithThingErrorBody` | `amazon_iot_core/errors/associate_wireless_device_with_thing_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.things.associate_wireless_gateway_with_thing

- **Route**: `PUT /wireless-gateways/{Id}/thing`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_wireless_gateway_with_thing(id_: str, *, body: WirelessGatewaysThingRequest | WirelessGatewaysThingRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateWirelessGatewayWithThingErrorBody]`
- **Error**: `AssociateWirelessGatewayWithThingErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WirelessGatewaysThingRequest` | `amazon_iot_core/models/wireless_gateways_thing_request.py` |
| `WirelessGatewaysThingRequestDict` | `amazon_iot_core/models/wireless_gateways_thing_request.py` |
| `AssociateWirelessGatewayWithThingErrorBody` | `amazon_iot_core/errors/associate_wireless_gateway_with_thing_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.things.attach_thing_principal2

- **Route**: `PUT /things/{thingName}/principals`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_thing_principal2(thing_name: str, x_amzn_principal: str, *, thing_principal_type: ThingPrincipalTypeListThingPrincipalsV2OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `x_amzn_principal`
- **Params**: `thing_name` — path `thingName` · `thing_principal_type` — query `thingPrincipalType` · `x_amzn_principal` — header `x-amzn-principal`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AttachThingPrincipal2ErrorBody]`
- **Error**: `AttachThingPrincipal2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingPrincipalTypeListThingPrincipalsV2OrStr` | `amazon_iot_core/models/enums/thing_principal_type_list_thing_principals_v2.py` |
| `AttachThingPrincipal2ErrorBody` | `amazon_iot_core/errors/attach_thing_principal2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.cancel_job_execution

- **Route**: `PUT /things/{thingName}/jobs/{jobId}/cancel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_job_execution(job_id: str, thing_name: str, *, force: bool | None = None, body: ThingsJobsCancelRequest | ThingsJobsCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `thing_name`
- **Params**: `job_id` — path `jobId` · `thing_name` — path `thingName` · `force` — query · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CancelJobExecutionErrorBody]`
- **Error**: `CancelJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InvalidStateTransitionException` [409] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsJobsCancelRequest` | `amazon_iot_core/models/things_jobs_cancel_request.py` |
| `ThingsJobsCancelRequestDict` | `amazon_iot_core/models/things_jobs_cancel_request.py` |
| `CancelJobExecutionErrorBody` | `amazon_iot_core/errors/cancel_job_execution_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InvalidStateTransitionException` | `amazon_iot_core/models/invalid_state_transition_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.create_thing

- **Route**: `POST /things/{thingName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_thing(thing_name: str, *, body: ThingsRequest | ThingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `body` — JSON body
- **Returns (parsed)**: `CreateThingResponse`
- **Returns (raw)**: `ApiResult[CreateThingResponse, CreateThingErrorBody]`
- **Error**: `CreateThingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ResourceAlreadyExistsException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsRequest` | `amazon_iot_core/models/things_request.py` |
| `ThingsRequestDict` | `amazon_iot_core/models/things_request.py` |
| `CreateThingResponse` | `amazon_iot_core/models/create_thing_response.py` |
| `CreateThingErrorBody` | `amazon_iot_core/errors/create_thing_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.delete_job_execution

- **Route**: `DELETE /things/{thingName}/jobs/{jobId}/executionNumber/{executionNumber}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_job_execution(job_id: str, thing_name: str, execution_number: int, *, force: bool | None = None, namespace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `thing_name`, `execution_number`
- **Params**: `job_id` — path `jobId` · `thing_name` — path `thingName` · `execution_number` — path `executionNumber` · `force` — query · `namespace_id` — query `namespaceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteJobExecutionErrorBody]`
- **Error**: `DeleteJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InvalidStateTransitionException` [409] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobExecutionErrorBody` | `amazon_iot_core/errors/delete_job_execution_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InvalidStateTransitionException` | `amazon_iot_core/models/invalid_state_transition_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.delete_thing

- **Route**: `DELETE /things/{thingName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_thing(thing_name: str, *, expected_version: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `expected_version` — query `expectedVersion`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteThingErrorBody]`
- **Error**: `DeleteThingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `VersionConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThingErrorBody` | `amazon_iot_core/errors/delete_thing_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.describe_job_execution2

- **Route**: `GET /things/{thingName}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_job_execution2(job_id: str, thing_name: str, *, execution_number: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `thing_name`
- **Params**: `job_id` — path `jobId` · `thing_name` — path `thingName` · `execution_number` — query `executionNumber`
- **Returns (parsed)**: `DescribeJobExecutionResponse`
- **Returns (raw)**: `ApiResult[DescribeJobExecutionResponse, DescribeJobExecution2ErrorBody]`
- **Error**: `DescribeJobExecution2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobExecutionResponse` | `amazon_iot_core/models/describe_job_execution_response.py` |
| `DescribeJobExecution2ErrorBody` | `amazon_iot_core/errors/describe_job_execution2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.describe_thing

- **Route**: `GET /things/{thingName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_thing(thing_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName`
- **Returns (parsed)**: `DescribeThingResponse`
- **Returns (raw)**: `ApiResult[DescribeThingResponse, DescribeThingErrorBody]`
- **Error**: `DescribeThingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeThingResponse` | `amazon_iot_core/models/describe_thing_response.py` |
| `DescribeThingErrorBody` | `amazon_iot_core/errors/describe_thing_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.detach_thing_principal2

- **Route**: `DELETE /things/{thingName}/principals`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_thing_principal2(thing_name: str, x_amzn_principal: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `x_amzn_principal`
- **Params**: `thing_name` — path `thingName` · `x_amzn_principal` — header `x-amzn-principal`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DetachThingPrincipal2ErrorBody]`
- **Error**: `DetachThingPrincipal2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetachThingPrincipal2ErrorBody` | `amazon_iot_core/errors/detach_thing_principal2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.disassociate_wireless_device_from_thing

- **Route**: `DELETE /wireless-devices/{Id}/thing`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def disassociate_wireless_device_from_thing(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateWirelessDeviceFromThingErrorBody]`
- **Error**: `DisassociateWirelessDeviceFromThingErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateWirelessDeviceFromThingErrorBody` | `amazon_iot_core/errors/disassociate_wireless_device_from_thing_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.things.disassociate_wireless_gateway_from_thing

- **Route**: `DELETE /wireless-gateways/{Id}/thing`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def disassociate_wireless_gateway_from_thing(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateWirelessGatewayFromThingErrorBody]`
- **Error**: `DisassociateWirelessGatewayFromThingErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateWirelessGatewayFromThingErrorBody` | `amazon_iot_core/errors/disassociate_wireless_gateway_from_thing_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.things.list_job_executions_for_job2

- **Route**: `GET /jobs/{jobId}/things`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_job_executions_for_job2(job_id: str, *, status: StatusVariantKeydvkOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListJobExecutionsForJobResponse`
- **Returns (raw)**: `ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJob2ErrorBody]`
- **Error**: `ListJobExecutionsForJob2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusVariantKeydvkOrStr` | `amazon_iot_core/models/enums/status_variant_keydvk.py` |
| `ListJobExecutionsForJobResponse` | `amazon_iot_core/models/list_job_executions_for_job_response.py` |
| `ListJobExecutionsForJob2ErrorBody` | `amazon_iot_core/errors/list_job_executions_for_job2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.list_job_executions_for_thing2

- **Route**: `GET /things/{thingName}/jobs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_job_executions_for_thing2(thing_name: str, *, status: StatusVariantKeydvkOrStr | None = None, namespace_id: str | None = None, max_results: int | None = None, next_token: str | None = None, job_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `status` — query · `namespace_id` — query `namespaceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `job_id` — query `jobId`
- **Returns (parsed)**: `ListJobExecutionsForThingResponse`
- **Returns (raw)**: `ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThing2ErrorBody]`
- **Error**: `ListJobExecutionsForThing2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusVariantKeydvkOrStr` | `amazon_iot_core/models/enums/status_variant_keydvk.py` |
| `ListJobExecutionsForThingResponse` | `amazon_iot_core/models/list_job_executions_for_thing_response.py` |
| `ListJobExecutionsForThing2ErrorBody` | `amazon_iot_core/errors/list_job_executions_for_thing2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.list_thing_groups_for_thing2

- **Route**: `GET /things/{thingName}/thing-groups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_thing_groups_for_thing2(thing_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListThingGroupsForThingResponse`
- **Returns (raw)**: `ApiResult[ListThingGroupsForThingResponse, ListThingGroupsForThing2ErrorBody]`
- **Error**: `ListThingGroupsForThing2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingGroupsForThingResponse` | `amazon_iot_core/models/list_thing_groups_for_thing_response.py` |
| `ListThingGroupsForThing2ErrorBody` | `amazon_iot_core/errors/list_thing_groups_for_thing2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.things.list_thing_principals2

- **Route**: `GET /things/{thingName}/principals`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_thing_principals2(thing_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListThingPrincipalsResponse`
- **Returns (raw)**: `ApiResult[ListThingPrincipalsResponse, ListThingPrincipals2ErrorBody]`
- **Error**: `ListThingPrincipals2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingPrincipalsResponse` | `amazon_iot_core/models/list_thing_principals_response.py` |
| `ListThingPrincipals2ErrorBody` | `amazon_iot_core/errors/list_thing_principals2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.list_things

- **Route**: `GET /things`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_things(*, next_token: str | None = None, max_results: int | None = None, attribute_name: str | None = None, attribute_value: str | None = None, thing_type_name: str | None = None, use_prefix_attribute_value: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `attribute_name` — query `attributeName` · `attribute_value` — query `attributeValue` · `thing_type_name` — query `thingTypeName` · `use_prefix_attribute_value` — query `usePrefixAttributeValue`
- **Returns (parsed)**: `ListThingsResponse`
- **Returns (raw)**: `ApiResult[ListThingsResponse, ListThingsErrorBody]`
- **Error**: `ListThingsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingsResponse` | `amazon_iot_core/models/list_things_response.py` |
| `ListThingsErrorBody` | `amazon_iot_core/errors/list_things_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.list_things_in_billing_group2

- **Route**: `GET /billing-groups/{billingGroupName}/things`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_things_in_billing_group2(billing_group_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `billing_group_name`
- **Params**: `billing_group_name` — path `billingGroupName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListThingsInBillingGroupResponse`
- **Returns (raw)**: `ApiResult[ListThingsInBillingGroupResponse, ListThingsInBillingGroup2ErrorBody]`
- **Error**: `ListThingsInBillingGroup2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingsInBillingGroupResponse` | `amazon_iot_core/models/list_things_in_billing_group_response.py` |
| `ListThingsInBillingGroup2ErrorBody` | `amazon_iot_core/errors/list_things_in_billing_group2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.things.list_things_in_thing_group2

- **Route**: `GET /thing-groups/{thingGroupName}/things`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_things_in_thing_group2(thing_group_name: str, *, recursive: bool | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`
- **Params**: `thing_group_name` — path `thingGroupName` · `recursive` — query · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListThingsInThingGroupResponse`
- **Returns (raw)**: `ApiResult[ListThingsInThingGroupResponse, ListThingsInThingGroup2ErrorBody]`
- **Error**: `ListThingsInThingGroup2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingsInThingGroupResponse` | `amazon_iot_core/models/list_things_in_thing_group_response.py` |
| `ListThingsInThingGroup2ErrorBody` | `amazon_iot_core/errors/list_things_in_thing_group2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.things.register_thing

- **Route**: `POST /things`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_thing(*, body: ThingsRequestRegisterThing | ThingsRequestRegisterThingDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterThingResponse`
- **Returns (raw)**: `ApiResult[RegisterThingResponse, RegisterThingErrorBody]`
- **Error**: `RegisterThingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsRequestRegisterThing` | `amazon_iot_core/models/things_request_register_thing.py` |
| `ThingsRequestRegisterThingDict` | `amazon_iot_core/models/things_request_register_thing.py` |
| `RegisterThingResponse` | `amazon_iot_core/models/register_thing_response.py` |
| `RegisterThingErrorBody` | `amazon_iot_core/errors/register_thing_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.things.update_thing

- **Route**: `PATCH /things/{thingName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_thing(thing_name: str, *, body: ThingsRequestUpdateThing | ThingsRequestUpdateThingDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateThingErrorBody]`
- **Error**: `UpdateThingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `VersionConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsRequestUpdateThing` | `amazon_iot_core/models/things_request_update_thing.py` |
| `ThingsRequestUpdateThingDict` | `amazon_iot_core/models/things_request_update_thing.py` |
| `UpdateThingErrorBody` | `amazon_iot_core/errors/update_thing_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

