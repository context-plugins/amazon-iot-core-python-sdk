<!-- Generated file — do not edit; regenerated with the SDK. -->

# Principals — operations

Accessor: `client.principals` · Source: `amazon_iot_core/apis/principals.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.principals.attach_thing_principal

- **Route**: `PUT /things/{thingName}/principals`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_thing_principal(thing_name: str, x_amzn_principal: str, *, thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `x_amzn_principal`
- **Params**: `thing_name` — path `thingName` · `thing_principal_type` — query `thingPrincipalType` · `x_amzn_principal` — header `x-amzn-principal`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AttachThingPrincipalErrorBody]`
- **Error**: `AttachThingPrincipalErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingPrincipalTypeVariantDzwnerOrStr` | `amazon_iot_core/models/enums/thing_principal_type_variant_dzwner.py` |
| `AttachThingPrincipalErrorBody` | `amazon_iot_core/errors/attach_thing_principal_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.principals.detach_thing_principal

- **Route**: `DELETE /things/{thingName}/principals`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_thing_principal(thing_name: str, x_amzn_principal: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `x_amzn_principal`
- **Params**: `thing_name` — path `thingName` · `x_amzn_principal` — header `x-amzn-principal`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DetachThingPrincipalErrorBody]`
- **Error**: `DetachThingPrincipalErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetachThingPrincipalErrorBody` | `amazon_iot_core/errors/detach_thing_principal_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.principals.list_principal_things

- **Route**: `GET /principals/things`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_principal_things(x_amzn_principal: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amzn_principal`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `x_amzn_principal` — header `x-amzn-principal`
- **Returns (parsed)**: `ListPrincipalThingsResponse`
- **Returns (raw)**: `ApiResult[ListPrincipalThingsResponse, ListPrincipalThingsErrorBody]`
- **Error**: `ListPrincipalThingsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPrincipalThingsResponse` | `amazon_iot_core/models/list_principal_things_response.py` |
| `ListPrincipalThingsErrorBody` | `amazon_iot_core/errors/list_principal_things_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.principals.list_principal_things_v2

- **Route**: `GET /principals/things-v2`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_principal_things_v2(x_amzn_principal: str, *, next_token: str | None = None, max_results: int | None = None, thing_principal_type: ThingPrincipalTypeVariantDzwnerOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amzn_principal`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `thing_principal_type` — query `thingPrincipalType` · `x_amzn_principal` — header `x-amzn-principal`
- **Returns (parsed)**: `ListPrincipalThingsV2Response`
- **Returns (raw)**: `ApiResult[ListPrincipalThingsV2Response, ListPrincipalThingsV2ErrorBody]`
- **Error**: `ListPrincipalThingsV2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingPrincipalTypeVariantDzwnerOrStr` | `amazon_iot_core/models/enums/thing_principal_type_variant_dzwner.py` |
| `ListPrincipalThingsV2Response` | `amazon_iot_core/models/list_principal_things_v2_response.py` |
| `ListPrincipalThingsV2ErrorBody` | `amazon_iot_core/errors/list_principal_things_v2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.principals.list_thing_principals

- **Route**: `GET /things/{thingName}/principals`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_thing_principals(thing_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListThingPrincipalsResponse`
- **Returns (raw)**: `ApiResult[ListThingPrincipalsResponse, ListThingPrincipalsErrorBody]`
- **Error**: `ListThingPrincipalsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingPrincipalsResponse` | `amazon_iot_core/models/list_thing_principals_response.py` |
| `ListThingPrincipalsErrorBody` | `amazon_iot_core/errors/list_thing_principals_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

