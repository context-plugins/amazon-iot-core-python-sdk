<!-- Generated file — do not edit; regenerated with the SDK. -->

# AttachedPolicies — operations

Accessor: `client.attached_policies` · Source: `amazon_iot_core/apis/attached_policies.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.attached_policies.list_attached_policies

- **Route**: `POST /attached-policies/{target}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_attached_policies(target: str, *, recursive: bool | None = None, marker: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `target`
- **Params**: `target` — path · `recursive` — query · `marker` — query · `page_size` — query `pageSize`
- **Returns (parsed)**: `ListAttachedPoliciesResponse`
- **Returns (raw)**: `ApiResult[ListAttachedPoliciesResponse, ListAttachedPoliciesErrorBody]`
- **Error**: `ListAttachedPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAttachedPoliciesResponse` | `amazon_iot_core/models/list_attached_policies_response.py` |
| `ListAttachedPoliciesErrorBody` | `amazon_iot_core/errors/list_attached_policies_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

