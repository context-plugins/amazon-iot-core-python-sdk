<!-- Generated file — do not edit; regenerated with the SDK. -->

# Shadows — operations

Accessor: `client.shadows` · Source: `amazon_iot_core/apis/shadows.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.shadows.delete_thing_shadow

- **Route**: `DELETE /things/{thingName}/shadow`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def delete_thing_shadow(thing_name: str, *, name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `name` — query
- **Returns (parsed)**: `DeleteThingShadowResponse`
- **Returns (raw)**: `ApiResult[DeleteThingShadowResponse, DeleteThingShadowErrorBody]`
- **Error**: `DeleteThingShadowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `MethodNotAllowedException` [405] · `UnsupportedDocumentEncodingException` [415] · `ThrottlingException` [429] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThingShadowResponse` | `amazon_iot_core/models/delete_thing_shadow_response.py` |
| `DeleteThingShadowErrorBody` | `amazon_iot_core/errors/delete_thing_shadow_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `MethodNotAllowedException` | `amazon_iot_core/models/method_not_allowed_exception.py` |
| `UnsupportedDocumentEncodingException` | `amazon_iot_core/models/unsupported_document_encoding_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.shadows.get_thing_shadow

- **Route**: `GET /things/{thingName}/shadow`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def get_thing_shadow(thing_name: str, *, name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `name` — query
- **Returns (parsed)**: `GetThingShadowResponse`
- **Returns (raw)**: `ApiResult[GetThingShadowResponse, GetThingShadowErrorBody]`
- **Error**: `GetThingShadowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `MethodNotAllowedException` [405] · `UnsupportedDocumentEncodingException` [415] · `ThrottlingException` [429] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetThingShadowResponse` | `amazon_iot_core/models/get_thing_shadow_response.py` |
| `GetThingShadowErrorBody` | `amazon_iot_core/errors/get_thing_shadow_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `MethodNotAllowedException` | `amazon_iot_core/models/method_not_allowed_exception.py` |
| `UnsupportedDocumentEncodingException` | `amazon_iot_core/models/unsupported_document_encoding_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.shadows.update_thing_shadow

- **Route**: `POST /things/{thingName}/shadow`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def update_thing_shadow(thing_name: str, *, name: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `name` — query · `body` — JSON body
- **Returns (parsed)**: `UpdateThingShadowResponse`
- **Returns (raw)**: `ApiResult[UpdateThingShadowResponse, UpdateThingShadowErrorBody]`
- **Error**: `UpdateThingShadowErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `MethodNotAllowedException` [405] · `DataAtsIotConflictException` [409] · `RequestEntityTooLargeException` [413] · `UnsupportedDocumentEncodingException` [415] · `ThrottlingException` [429] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateThingShadowResponse` | `amazon_iot_core/models/update_thing_shadow_response.py` |
| `UpdateThingShadowErrorBody` | `amazon_iot_core/errors/update_thing_shadow_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `MethodNotAllowedException` | `amazon_iot_core/models/method_not_allowed_exception.py` |
| `DataAtsIotConflictException` | `amazon_iot_core/models/data_ats_iot_conflict_exception.py` |
| `RequestEntityTooLargeException` | `amazon_iot_core/models/request_entity_too_large_exception.py` |
| `UnsupportedDocumentEncodingException` | `amazon_iot_core/models/unsupported_document_encoding_exception.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

