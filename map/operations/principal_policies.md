<!-- Generated file — do not edit; regenerated with the SDK. -->

# PrincipalPolicies — operations

Accessor: `client.principal_policies` · Source: `amazon_iot_core/apis/principal_policies.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.principal_policies.attach_principal_policy

- **Route**: `PUT /principal-policies/{policyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_principal_policy(policy_name: str, x_amzn_iot_principal: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `x_amzn_iot_principal`
- **Params**: `policy_name` — path `policyName` · `x_amzn_iot_principal` — header `x-amzn-iot-principal`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AttachPrincipalPolicyErrorBody]`
- **Error**: `AttachPrincipalPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachPrincipalPolicyErrorBody` | `amazon_iot_core/errors/attach_principal_policy_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.principal_policies.detach_principal_policy

- **Route**: `DELETE /principal-policies/{policyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_principal_policy(policy_name: str, x_amzn_iot_principal: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `x_amzn_iot_principal`
- **Params**: `policy_name` — path `policyName` · `x_amzn_iot_principal` — header `x-amzn-iot-principal`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DetachPrincipalPolicyErrorBody]`
- **Error**: `DetachPrincipalPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetachPrincipalPolicyErrorBody` | `amazon_iot_core/errors/detach_principal_policy_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.principal_policies.list_principal_policies

- **Route**: `GET /principal-policies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_principal_policies(x_amzn_iot_principal: str, *, marker: str | None = None, page_size: int | None = None, is_ascending_order: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amzn_iot_principal`
- **Params**: `marker` — query · `page_size` — query `pageSize` · `is_ascending_order` — query `isAscendingOrder` · `x_amzn_iot_principal` — header `x-amzn-iot-principal`
- **Returns (parsed)**: `ListPrincipalPoliciesResponse`
- **Returns (raw)**: `ApiResult[ListPrincipalPoliciesResponse, ListPrincipalPoliciesErrorBody]`
- **Error**: `ListPrincipalPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPrincipalPoliciesResponse` | `amazon_iot_core/models/list_principal_policies_response.py` |
| `ListPrincipalPoliciesErrorBody` | `amazon_iot_core/errors/list_principal_policies_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

