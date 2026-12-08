<!-- Generated file — do not edit; regenerated with the SDK. -->

# MulticastGroups — operations

Accessor: `client.multicast_groups` · Source: `amazon_iot_core/apis/multicast_groups.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.multicast_groups.associate_multicast_group_with_fuota_task

- **Route**: `PUT /fuota-tasks/{Id}/multicast-group`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_multicast_group_with_fuota_task(id_: str, *, body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AssociateMulticastGroupWithFuotaTaskErrorBody]`
- **Error**: `AssociateMulticastGroupWithFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FuotaTasksMulticastGroupRequest` | `amazon_iot_core/models/fuota_tasks_multicast_group_request.py` |
| `FuotaTasksMulticastGroupRequestDict` | `amazon_iot_core/models/fuota_tasks_multicast_group_request.py` |
| `AssociateMulticastGroupWithFuotaTaskErrorBody` | `amazon_iot_core/errors/associate_multicast_group_with_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.multicast_groups.create_multicast_group

- **Route**: `POST /multicast-groups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_multicast_group(*, body: MulticastGroupsRequest | MulticastGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateMulticastGroupResponse`
- **Returns (raw)**: `ApiResult[CreateMulticastGroupResponse, CreateMulticastGroupErrorBody]`
- **Error**: `CreateMulticastGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MulticastGroupsRequest` | `amazon_iot_core/models/multicast_groups_request.py` |
| `MulticastGroupsRequestDict` | `amazon_iot_core/models/multicast_groups_request.py` |
| `CreateMulticastGroupResponse` | `amazon_iot_core/models/create_multicast_group_response.py` |
| `CreateMulticastGroupErrorBody` | `amazon_iot_core/errors/create_multicast_group_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.multicast_groups.delete_multicast_group

- **Route**: `DELETE /multicast-groups/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_multicast_group(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMulticastGroupErrorBody]`
- **Error**: `DeleteMulticastGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMulticastGroupErrorBody` | `amazon_iot_core/errors/delete_multicast_group_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.multicast_groups.disassociate_multicast_group_from_fuota_task

- **Route**: `DELETE /fuota-tasks/{Id}/multicast-groups/{MulticastGroupId}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def disassociate_multicast_group_from_fuota_task(id_: str, multicast_group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `multicast_group_id`
- **Params**: `id_` — path `Id` · `multicast_group_id` — path `MulticastGroupId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DisassociateMulticastGroupFromFuotaTaskErrorBody]`
- **Error**: `DisassociateMulticastGroupFromFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateMulticastGroupFromFuotaTaskErrorBody` | `amazon_iot_core/errors/disassociate_multicast_group_from_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.multicast_groups.get_multicast_group

- **Route**: `GET /multicast-groups/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_multicast_group(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id`
- **Returns (parsed)**: `GetMulticastGroupResponse`
- **Returns (raw)**: `ApiResult[GetMulticastGroupResponse, GetMulticastGroupErrorBody]`
- **Error**: `GetMulticastGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetMulticastGroupResponse` | `amazon_iot_core/models/get_multicast_group_response.py` |
| `GetMulticastGroupErrorBody` | `amazon_iot_core/errors/get_multicast_group_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.multicast_groups.list_multicast_groups

- **Route**: `GET /multicast-groups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_multicast_groups(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListMulticastGroupsResponse`
- **Returns (raw)**: `ApiResult[ListMulticastGroupsResponse, ListMulticastGroupsErrorBody]`
- **Error**: `ListMulticastGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMulticastGroupsResponse` | `amazon_iot_core/models/list_multicast_groups_response.py` |
| `ListMulticastGroupsErrorBody` | `amazon_iot_core/errors/list_multicast_groups_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.multicast_groups.list_multicast_groups_by_fuota_task

- **Route**: `GET /fuota-tasks/{Id}/multicast-groups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_multicast_groups_by_fuota_task(id_: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListMulticastGroupsByFuotaTaskResponse`
- **Returns (raw)**: `ApiResult[ListMulticastGroupsByFuotaTaskResponse, ListMulticastGroupsByFuotaTaskErrorBody]`
- **Error**: `ListMulticastGroupsByFuotaTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListMulticastGroupsByFuotaTaskResponse` | `amazon_iot_core/models/list_multicast_groups_by_fuota_task_response.py` |
| `ListMulticastGroupsByFuotaTaskErrorBody` | `amazon_iot_core/errors/list_multicast_groups_by_fuota_task_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.multicast_groups.update_multicast_group

- **Route**: `PATCH /multicast-groups/{Id}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_multicast_group(id_: str, *, body: MulticastGroupsRequestUpdateMulticastGroup | MulticastGroupsRequestUpdateMulticastGroupDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `Id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateMulticastGroupErrorBody]`
- **Error**: `UpdateMulticastGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MulticastGroupsRequestUpdateMulticastGroup` | `amazon_iot_core/models/multicast_groups_request_update_multicast_group.py` |
| `MulticastGroupsRequestUpdateMulticastGroupDict` | `amazon_iot_core/models/multicast_groups_request_update_multicast_group.py` |
| `UpdateMulticastGroupErrorBody` | `amazon_iot_core/errors/update_multicast_group_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

