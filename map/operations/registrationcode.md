<!-- Generated file — do not edit; regenerated with the SDK. -->

# Registrationcode — operations

Accessor: `client.registrationcode` · Source: `amazon_iot_core/apis/registrationcode.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.registrationcode.delete_registration_code

- **Route**: `DELETE /registrationcode`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_registration_code(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteRegistrationCodeErrorBody]`
- **Error**: `DeleteRegistrationCodeErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRegistrationCodeErrorBody` | `amazon_iot_core/errors/delete_registration_code_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.registrationcode.get_registration_code

- **Route**: `GET /registrationcode`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_registration_code(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetRegistrationCodeResponse`
- **Returns (raw)**: `ApiResult[GetRegistrationCodeResponse, GetRegistrationCodeErrorBody]`
- **Error**: `GetRegistrationCodeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRegistrationCodeResponse` | `amazon_iot_core/models/get_registration_code_response.py` |
| `GetRegistrationCodeErrorBody` | `amazon_iot_core/errors/get_registration_code_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

