<!-- Generated file — do not edit; regenerated with the SDK. -->

# Untag — operations

Accessor: `client.untag` · Source: `amazon_iot_core/apis/untag.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.untag.untag_resource2

- **Route**: `POST /untag`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource2(*, body: UntagRequest | UntagRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResource2ErrorBody]`
- **Error**: `UntagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagRequest` | `amazon_iot_core/models/untag_request.py` |
| `UntagRequestDict` | `amazon_iot_core/models/untag_request.py` |
| `UntagResource2ErrorBody` | `amazon_iot_core/errors/untag_resource2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

