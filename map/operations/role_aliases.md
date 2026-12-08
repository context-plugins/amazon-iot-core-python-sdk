<!-- Generated file — do not edit; regenerated with the SDK. -->

# RoleAliases — operations

Accessor: `client.role_aliases` · Source: `amazon_iot_core/apis/role_aliases.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.role_aliases.create_role_alias

- **Route**: `POST /role-aliases/{roleAlias}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_role_alias(role_alias: str, *, body: RoleAliasesRequest | RoleAliasesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `role_alias`
- **Params**: `role_alias` — path `roleAlias` · `body` — JSON body
- **Returns (parsed)**: `CreateRoleAliasResponse`
- **Returns (raw)**: `ApiResult[CreateRoleAliasResponse, CreateRoleAliasErrorBody]`
- **Error**: `CreateRoleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoleAliasesRequest` | `amazon_iot_core/models/role_aliases_request.py` |
| `RoleAliasesRequestDict` | `amazon_iot_core/models/role_aliases_request.py` |
| `CreateRoleAliasResponse` | `amazon_iot_core/models/create_role_alias_response.py` |
| `CreateRoleAliasErrorBody` | `amazon_iot_core/errors/create_role_alias_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.role_aliases.delete_role_alias

- **Route**: `DELETE /role-aliases/{roleAlias}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_role_alias(role_alias: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `role_alias`
- **Params**: `role_alias` — path `roleAlias`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRoleAliasErrorBody]`
- **Error**: `DeleteRoleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `DeleteConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRoleAliasErrorBody` | `amazon_iot_core/errors/delete_role_alias_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `DeleteConflictException` | `amazon_iot_core/models/delete_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.role_aliases.describe_role_alias

- **Route**: `GET /role-aliases/{roleAlias}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_role_alias(role_alias: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `role_alias`
- **Params**: `role_alias` — path `roleAlias`
- **Returns (parsed)**: `DescribeRoleAliasResponse`
- **Returns (raw)**: `ApiResult[DescribeRoleAliasResponse, DescribeRoleAliasErrorBody]`
- **Error**: `DescribeRoleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeRoleAliasResponse` | `amazon_iot_core/models/describe_role_alias_response.py` |
| `DescribeRoleAliasErrorBody` | `amazon_iot_core/errors/describe_role_alias_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.role_aliases.list_role_aliases

- **Route**: `GET /role-aliases`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_role_aliases(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page_size` — query `pageSize` · `marker` — query · `is_ascending_order` — query `isAscendingOrder`
- **Returns (parsed)**: `ListRoleAliasesResponse`
- **Returns (raw)**: `ApiResult[ListRoleAliasesResponse, ListRoleAliasesErrorBody]`
- **Error**: `ListRoleAliasesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRoleAliasesResponse` | `amazon_iot_core/models/list_role_aliases_response.py` |
| `ListRoleAliasesErrorBody` | `amazon_iot_core/errors/list_role_aliases_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.role_aliases.update_role_alias

- **Route**: `PUT /role-aliases/{roleAlias}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_role_alias(role_alias: str, *, body: RoleAliasesRequestUpdateRoleAlias | RoleAliasesRequestUpdateRoleAliasDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `role_alias`
- **Params**: `role_alias` — path `roleAlias` · `body` — JSON body
- **Returns (parsed)**: `UpdateRoleAliasResponse`
- **Returns (raw)**: `ApiResult[UpdateRoleAliasResponse, UpdateRoleAliasErrorBody]`
- **Error**: `UpdateRoleAliasErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RoleAliasesRequestUpdateRoleAlias` | `amazon_iot_core/models/role_aliases_request_update_role_alias.py` |
| `RoleAliasesRequestUpdateRoleAliasDict` | `amazon_iot_core/models/role_aliases_request_update_role_alias.py` |
| `UpdateRoleAliasResponse` | `amazon_iot_core/models/update_role_alias_response.py` |
| `UpdateRoleAliasErrorBody` | `amazon_iot_core/errors/update_role_alias_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

