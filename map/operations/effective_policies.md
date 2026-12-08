<!-- Generated file — do not edit; regenerated with the SDK. -->

# EffectivePolicies — operations

Accessor: `client.effective_policies` · Source: `amazon_iot_core/apis/effective_policies.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.effective_policies.get_effective_policies

- **Route**: `POST /effective-policies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_effective_policies(*, thing_name: str | None = None, body: EffectivePoliciesRequest | EffectivePoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `thing_name` — query `thingName` · `body` — JSON body
- **Returns (parsed)**: `GetEffectivePoliciesResponse`
- **Returns (raw)**: `ApiResult[GetEffectivePoliciesResponse, GetEffectivePoliciesErrorBody]`
- **Error**: `GetEffectivePoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EffectivePoliciesRequest` | `amazon_iot_core/models/effective_policies_request.py` |
| `EffectivePoliciesRequestDict` | `amazon_iot_core/models/effective_policies_request.py` |
| `GetEffectivePoliciesResponse` | `amazon_iot_core/models/get_effective_policies_response.py` |
| `GetEffectivePoliciesErrorBody` | `amazon_iot_core/errors/get_effective_policies_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

