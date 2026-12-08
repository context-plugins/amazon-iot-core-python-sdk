<!-- Generated file — do not edit; regenerated with the SDK. -->

# PolicyPrincipals — operations

Accessor: `client.policy_principals` · Source: `amazon_iot_core/apis/policy_principals.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy_principals.list_policy_principals

- **Route**: `GET /policy-principals`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_policy_principals(x_amzn_iot_policy: str, *, marker: str | None = None, page_size: int | None = None, is_ascending_order: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amzn_iot_policy`
- **Params**: `marker` — query · `page_size` — query `pageSize` · `is_ascending_order` — query `isAscendingOrder` · `x_amzn_iot_policy` — header `x-amzn-iot-policy`
- **Returns (parsed)**: `ListPolicyPrincipalsResponse`
- **Returns (raw)**: `ApiResult[ListPolicyPrincipalsResponse, ListPolicyPrincipalsErrorBody]`
- **Error**: `ListPolicyPrincipalsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyPrincipalsResponse` | `amazon_iot_core/models/list_policy_principals_response.py` |
| `ListPolicyPrincipalsErrorBody` | `amazon_iot_core/errors/list_policy_principals_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

