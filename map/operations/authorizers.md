<!-- Generated file — do not edit; regenerated with the SDK. -->

# Authorizers — operations

Accessor: `client.authorizers` · Source: `amazon_iot_core/apis/authorizers.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.authorizers.list_authorizers2

- **Route**: `GET /authorizers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_authorizers2(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, status: StatusListAuthorizersOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page_size` — query `pageSize` · `marker` — query · `is_ascending_order` — query `isAscendingOrder` · `status` — query
- **Returns (parsed)**: `ListAuthorizersResponse`
- **Returns (raw)**: `ApiResult[ListAuthorizersResponse, ListAuthorizers2ErrorBody]`
- **Error**: `ListAuthorizers2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListAuthorizersOrStr` | `amazon_iot_core/models/enums/status_list_authorizers.py` |
| `ListAuthorizersResponse` | `amazon_iot_core/models/list_authorizers_response.py` |
| `ListAuthorizers2ErrorBody` | `amazon_iot_core/errors/list_authorizers2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

