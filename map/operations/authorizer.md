<!-- Generated file — do not edit; regenerated with the SDK. -->

# Authorizer — operations

Accessor: `client.authorizer` · Source: `amazon_iot_core/apis/authorizer.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.authorizer.create_authorizer

- **Route**: `POST /authorizer/{authorizerName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_authorizer(authorizer_name: str, *, body: AuthorizerRequest | AuthorizerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`
- **Params**: `authorizer_name` — path `authorizerName` · `body` — JSON body
- **Returns (parsed)**: `CreateAuthorizerResponse`
- **Returns (raw)**: `ApiResult[CreateAuthorizerResponse, CreateAuthorizerErrorBody]`
- **Error**: `CreateAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorizerRequest` | `amazon_iot_core/models/authorizer_request.py` |
| `AuthorizerRequestDict` | `amazon_iot_core/models/authorizer_request.py` |
| `CreateAuthorizerResponse` | `amazon_iot_core/models/create_authorizer_response.py` |
| `CreateAuthorizerErrorBody` | `amazon_iot_core/errors/create_authorizer_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.authorizer.delete_authorizer

- **Route**: `DELETE /authorizer/{authorizerName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_authorizer(authorizer_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`
- **Params**: `authorizer_name` — path `authorizerName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAuthorizerErrorBody]`
- **Error**: `DeleteAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `DeleteConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAuthorizerErrorBody` | `amazon_iot_core/errors/delete_authorizer_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `DeleteConflictException` | `amazon_iot_core/models/delete_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.authorizer.describe_authorizer

- **Route**: `GET /authorizer/{authorizerName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_authorizer(authorizer_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`
- **Params**: `authorizer_name` — path `authorizerName`
- **Returns (parsed)**: `DescribeAuthorizerResponse`
- **Returns (raw)**: `ApiResult[DescribeAuthorizerResponse, DescribeAuthorizerErrorBody]`
- **Error**: `DescribeAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAuthorizerResponse` | `amazon_iot_core/models/describe_authorizer_response.py` |
| `DescribeAuthorizerErrorBody` | `amazon_iot_core/errors/describe_authorizer_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.authorizer.list_authorizers

- **Route**: `GET /authorizers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_authorizers(*, page_size: int | None = None, marker: str | None = None, is_ascending_order: bool | None = None, status: StatusListAuthorizersOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `page_size` — query `pageSize` · `marker` — query · `is_ascending_order` — query `isAscendingOrder` · `status` — query
- **Returns (parsed)**: `ListAuthorizersResponse`
- **Returns (raw)**: `ApiResult[ListAuthorizersResponse, ListAuthorizersErrorBody]`
- **Error**: `ListAuthorizersErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListAuthorizersOrStr` | `amazon_iot_core/models/enums/status_list_authorizers.py` |
| `ListAuthorizersResponse` | `amazon_iot_core/models/list_authorizers_response.py` |
| `ListAuthorizersErrorBody` | `amazon_iot_core/errors/list_authorizers_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.authorizer.test_invoke_authorizer

- **Route**: `POST /authorizer/{authorizerName}/test`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def test_invoke_authorizer(authorizer_name: str, *, body: AuthorizerTestRequest | AuthorizerTestRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`
- **Params**: `authorizer_name` — path `authorizerName` · `body` — JSON body
- **Returns (parsed)**: `TestInvokeAuthorizerResponse`
- **Returns (raw)**: `ApiResult[TestInvokeAuthorizerResponse, TestInvokeAuthorizerErrorBody]`
- **Error**: `TestInvokeAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorizerTestRequest` | `amazon_iot_core/models/authorizer_test_request.py` |
| `AuthorizerTestRequestDict` | `amazon_iot_core/models/authorizer_test_request.py` |
| `TestInvokeAuthorizerResponse` | `amazon_iot_core/models/test_invoke_authorizer_response.py` |
| `TestInvokeAuthorizerErrorBody` | `amazon_iot_core/errors/test_invoke_authorizer_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.authorizer.update_authorizer

- **Route**: `PUT /authorizer/{authorizerName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_authorizer(authorizer_name: str, *, body: AuthorizerRequestUpdateAuthorizer | AuthorizerRequestUpdateAuthorizerDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `authorizer_name`
- **Params**: `authorizer_name` — path `authorizerName` · `body` — JSON body
- **Returns (parsed)**: `UpdateAuthorizerResponse`
- **Returns (raw)**: `ApiResult[UpdateAuthorizerResponse, UpdateAuthorizerErrorBody]`
- **Error**: `UpdateAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuthorizerRequestUpdateAuthorizer` | `amazon_iot_core/models/authorizer_request_update_authorizer.py` |
| `AuthorizerRequestUpdateAuthorizerDict` | `amazon_iot_core/models/authorizer_request_update_authorizer.py` |
| `UpdateAuthorizerResponse` | `amazon_iot_core/models/update_authorizer_response.py` |
| `UpdateAuthorizerErrorBody` | `amazon_iot_core/errors/update_authorizer_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

