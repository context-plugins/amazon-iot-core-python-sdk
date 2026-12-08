<!-- Generated file — do not edit; regenerated with the SDK. -->

# TargetPolicies — operations

Accessor: `client.target_policies` · Source: `amazon_iot_core/apis/target_policies.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.target_policies.attach_policy

- **Route**: `PUT /target-policies/{policyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_policy(policy_name: str, *, body: TargetPoliciesRequest | TargetPoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, AttachPolicyErrorBody]`
- **Error**: `AttachPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TargetPoliciesRequest` | `amazon_iot_core/models/target_policies_request.py` |
| `TargetPoliciesRequestDict` | `amazon_iot_core/models/target_policies_request.py` |
| `AttachPolicyErrorBody` | `amazon_iot_core/errors/attach_policy_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.target_policies.detach_policy

- **Route**: `POST /target-policies/{policyName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_policy(policy_name: str, *, body: TargetPoliciesRequestDetachPolicy | TargetPoliciesRequestDetachPolicyDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DetachPolicyErrorBody]`
- **Error**: `DetachPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TargetPoliciesRequestDetachPolicy` | `amazon_iot_core/models/target_policies_request_detach_policy.py` |
| `TargetPoliciesRequestDetachPolicyDict` | `amazon_iot_core/models/target_policies_request_detach_policy.py` |
| `DetachPolicyErrorBody` | `amazon_iot_core/errors/detach_policy_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

