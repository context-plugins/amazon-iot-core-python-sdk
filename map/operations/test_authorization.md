<!-- Generated file — do not edit; regenerated with the SDK. -->

# TestAuthorization — operations

Accessor: `client.test_authorization` · Source: `amazon_iot_core/apis/test_authorization.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.test_authorization.test_authorization

- **Route**: `POST /test-authorization`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def test_authorization(*, client_id: str | None = None, body: TestAuthorizationRequest | TestAuthorizationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `client_id` — query `clientId` · `body` — JSON body
- **Returns (parsed)**: `TestAuthorizationResponse`
- **Returns (raw)**: `ApiResult[TestAuthorizationResponse, TestAuthorizationErrorBody]`
- **Error**: `TestAuthorizationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TestAuthorizationRequest` | `amazon_iot_core/models/test_authorization_request.py` |
| `TestAuthorizationRequestDict` | `amazon_iot_core/models/test_authorization_request.py` |
| `TestAuthorizationResponse` | `amazon_iot_core/models/test_authorization_response.py` |
| `TestAuthorizationErrorBody` | `amazon_iot_core/errors/test_authorization_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

