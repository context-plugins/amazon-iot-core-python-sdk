<!-- Generated file — do not edit; regenerated with the SDK. -->

# DefaultAuthorizer — operations

Accessor: `client.default_authorizer` · Source: `amazon_iot_core/apis/default_authorizer.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.default_authorizer.clear_default_authorizer

- **Route**: `DELETE /default-authorizer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def clear_default_authorizer(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ClearDefaultAuthorizerErrorBody]`
- **Error**: `ClearDefaultAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClearDefaultAuthorizerErrorBody` | `amazon_iot_core/errors/clear_default_authorizer_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.default_authorizer.describe_default_authorizer

- **Route**: `GET /default-authorizer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_default_authorizer(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DescribeDefaultAuthorizerResponse`
- **Returns (raw)**: `ApiResult[DescribeDefaultAuthorizerResponse, DescribeDefaultAuthorizerErrorBody]`
- **Error**: `DescribeDefaultAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDefaultAuthorizerResponse` | `amazon_iot_core/models/describe_default_authorizer_response.py` |
| `DescribeDefaultAuthorizerErrorBody` | `amazon_iot_core/errors/describe_default_authorizer_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.default_authorizer.set_default_authorizer

- **Route**: `POST /default-authorizer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_default_authorizer(*, body: DefaultAuthorizerRequest | DefaultAuthorizerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SetDefaultAuthorizerResponse`
- **Returns (raw)**: `ApiResult[SetDefaultAuthorizerResponse, SetDefaultAuthorizerErrorBody]`
- **Error**: `SetDefaultAuthorizerErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ResourceAlreadyExistsException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DefaultAuthorizerRequest` | `amazon_iot_core/models/default_authorizer_request.py` |
| `DefaultAuthorizerRequestDict` | `amazon_iot_core/models/default_authorizer_request.py` |
| `SetDefaultAuthorizerResponse` | `amazon_iot_core/models/set_default_authorizer_response.py` |
| `SetDefaultAuthorizerErrorBody` | `amazon_iot_core/errors/set_default_authorizer_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

