<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policies — operations

Accessor: `client.policies` · Source: `amazon_iot_core/apis/policies.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policies.create_policy

- **Route**: `POST /policies/{policyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_policy(policy_name: str, *, body: PoliciesRequest | PoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName` · `body` — JSON body
- **Returns (parsed)**: `CreatePolicyResponse`
- **Returns (raw)**: `ApiResult[CreatePolicyResponse, CreatePolicyErrorBody]`
- **Error**: `CreatePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceAlreadyExistsException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PoliciesRequest` | `amazon_iot_core/models/policies_request.py` |
| `PoliciesRequestDict` | `amazon_iot_core/models/policies_request.py` |
| `CreatePolicyResponse` | `amazon_iot_core/models/create_policy_response.py` |
| `CreatePolicyErrorBody` | `amazon_iot_core/errors/create_policy_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.policies.create_policy_version

- **Route**: `POST /policies/{policyName}/version`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_policy_version(policy_name: str, *, set_as_default: bool | None = None, body: PoliciesVersionRequest | PoliciesVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName` · `set_as_default` — query `setAsDefault` · `body` — JSON body
- **Returns (parsed)**: `CreatePolicyVersionResponse`
- **Returns (raw)**: `ApiResult[CreatePolicyVersionResponse, CreatePolicyVersionErrorBody]`
- **Error**: `CreatePolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `VersionsLimitExceededException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PoliciesVersionRequest` | `amazon_iot_core/models/policies_version_request.py` |
| `PoliciesVersionRequestDict` | `amazon_iot_core/models/policies_version_request.py` |
| `CreatePolicyVersionResponse` | `amazon_iot_core/models/create_policy_version_response.py` |
| `CreatePolicyVersionErrorBody` | `amazon_iot_core/errors/create_policy_version_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `VersionsLimitExceededException` | `amazon_iot_core/models/versions_limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.policies.delete_policy

- **Route**: `DELETE /policies/{policyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_policy(policy_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeletePolicyErrorBody]`
- **Error**: `DeletePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `DeleteConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePolicyErrorBody` | `amazon_iot_core/errors/delete_policy_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `DeleteConflictException` | `amazon_iot_core/models/delete_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.policies.delete_policy_version

- **Route**: `DELETE /policies/{policyName}/version/{policyVersionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_policy_version(policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `policy_version_id`
- **Params**: `policy_name` — path `policyName` · `policy_version_id` — path `policyVersionId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeletePolicyVersionErrorBody]`
- **Error**: `DeletePolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `DeleteConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePolicyVersionErrorBody` | `amazon_iot_core/errors/delete_policy_version_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `DeleteConflictException` | `amazon_iot_core/models/delete_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.policies.get_policy

- **Route**: `GET /policies/{policyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_policy(policy_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName`
- **Returns (parsed)**: `GetPolicyResponse`
- **Returns (raw)**: `ApiResult[GetPolicyResponse, GetPolicyErrorBody]`
- **Error**: `GetPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyResponse` | `amazon_iot_core/models/get_policy_response.py` |
| `GetPolicyErrorBody` | `amazon_iot_core/errors/get_policy_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.policies.get_policy_version

- **Route**: `GET /policies/{policyName}/version/{policyVersionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_policy_version(policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `policy_version_id`
- **Params**: `policy_name` — path `policyName` · `policy_version_id` — path `policyVersionId`
- **Returns (parsed)**: `GetPolicyVersionResponse`
- **Returns (raw)**: `ApiResult[GetPolicyVersionResponse, GetPolicyVersionErrorBody]`
- **Error**: `GetPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyVersionResponse` | `amazon_iot_core/models/get_policy_version_response.py` |
| `GetPolicyVersionErrorBody` | `amazon_iot_core/errors/get_policy_version_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.policies.list_policies

- **Route**: `GET /policies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_policies(*, marker: str | None = None, page_size: int | None = None, is_ascending_order: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `marker` — query · `page_size` — query `pageSize` · `is_ascending_order` — query `isAscendingOrder`
- **Returns (parsed)**: `ListPoliciesResponse`
- **Returns (raw)**: `ApiResult[ListPoliciesResponse, ListPoliciesErrorBody]`
- **Error**: `ListPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPoliciesResponse` | `amazon_iot_core/models/list_policies_response.py` |
| `ListPoliciesErrorBody` | `amazon_iot_core/errors/list_policies_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.policies.list_policy_versions

- **Route**: `GET /policies/{policyName}/version`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_policy_versions(policy_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName`
- **Returns (parsed)**: `ListPolicyVersionsResponse`
- **Returns (raw)**: `ApiResult[ListPolicyVersionsResponse, ListPolicyVersionsErrorBody]`
- **Error**: `ListPolicyVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyVersionsResponse` | `amazon_iot_core/models/list_policy_versions_response.py` |
| `ListPolicyVersionsErrorBody` | `amazon_iot_core/errors/list_policy_versions_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.policies.set_default_policy_version

- **Route**: `PATCH /policies/{policyName}/version/{policyVersionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_default_policy_version(policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `policy_version_id`
- **Params**: `policy_name` — path `policyName` · `policy_version_id` — path `policyVersionId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, SetDefaultPolicyVersionErrorBody]`
- **Error**: `SetDefaultPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SetDefaultPolicyVersionErrorBody` | `amazon_iot_core/errors/set_default_policy_version_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

