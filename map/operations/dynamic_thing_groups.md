<!-- Generated file — do not edit; regenerated with the SDK. -->

# DynamicThingGroups — operations

Accessor: `client.dynamic_thing_groups` · Source: `amazon_iot_core/apis/dynamic_thing_groups.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.dynamic_thing_groups.create_dynamic_thing_group

- **Route**: `POST /dynamic-thing-groups/{thingGroupName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_dynamic_thing_group(thing_group_name: str, *, body: DynamicThingGroupsRequest | DynamicThingGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`
- **Params**: `thing_group_name` — path `thingGroupName` · `body` — JSON body
- **Returns (parsed)**: `CreateDynamicThingGroupResponse`
- **Returns (raw)**: `ApiResult[CreateDynamicThingGroupResponse, CreateDynamicThingGroupErrorBody]`
- **Error**: `CreateDynamicThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidQueryException` [400] · `ResourceNotFoundException` [404] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DynamicThingGroupsRequest` | `amazon_iot_core/models/dynamic_thing_groups_request.py` |
| `DynamicThingGroupsRequestDict` | `amazon_iot_core/models/dynamic_thing_groups_request.py` |
| `CreateDynamicThingGroupResponse` | `amazon_iot_core/models/create_dynamic_thing_group_response.py` |
| `CreateDynamicThingGroupErrorBody` | `amazon_iot_core/errors/create_dynamic_thing_group_error.py` |
| `InvalidQueryException` | `amazon_iot_core/models/invalid_query_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.dynamic_thing_groups.delete_dynamic_thing_group

- **Route**: `DELETE /dynamic-thing-groups/{thingGroupName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_dynamic_thing_group(thing_group_name: str, *, expected_version: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`
- **Params**: `thing_group_name` — path `thingGroupName` · `expected_version` — query `expectedVersion`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDynamicThingGroupErrorBody]`
- **Error**: `DeleteDynamicThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `VersionConflictException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDynamicThingGroupErrorBody` | `amazon_iot_core/errors/delete_dynamic_thing_group_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.dynamic_thing_groups.update_dynamic_thing_group

- **Route**: `PATCH /dynamic-thing-groups/{thingGroupName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_dynamic_thing_group(thing_group_name: str, *, body: DynamicThingGroupsRequestUpdateDynamicThingGroup | DynamicThingGroupsRequestUpdateDynamicThingGroupDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_group_name`
- **Params**: `thing_group_name` — path `thingGroupName` · `body` — JSON body
- **Returns (parsed)**: `UpdateDynamicThingGroupResponse`
- **Returns (raw)**: `ApiResult[UpdateDynamicThingGroupResponse, UpdateDynamicThingGroupErrorBody]`
- **Error**: `UpdateDynamicThingGroupErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidQueryException` [400] · `ResourceNotFoundException` [404] · `VersionConflictException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DynamicThingGroupsRequestUpdateDynamicThingGroup` | `amazon_iot_core/models/dynamic_thing_groups_request_update_dynamic_thing_group.py` |
| `DynamicThingGroupsRequestUpdateDynamicThingGroupDict` | `amazon_iot_core/models/dynamic_thing_groups_request_update_dynamic_thing_group.py` |
| `UpdateDynamicThingGroupResponse` | `amazon_iot_core/models/update_dynamic_thing_group_response.py` |
| `UpdateDynamicThingGroupErrorBody` | `amazon_iot_core/errors/update_dynamic_thing_group_error.py` |
| `InvalidQueryException` | `amazon_iot_core/models/invalid_query_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

