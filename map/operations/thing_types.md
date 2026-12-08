<!-- Generated file — do not edit; regenerated with the SDK. -->

# ThingTypes — operations

Accessor: `client.thing_types` · Source: `amazon_iot_core/apis/thing_types.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.thing_types.create_thing_type

- **Route**: `POST /thing-types/{thingTypeName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_thing_type(thing_type_name: str, *, body: ThingTypesRequest | ThingTypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_type_name`
- **Params**: `thing_type_name` — path `thingTypeName` · `body` — JSON body
- **Returns (parsed)**: `CreateThingTypeResponse`
- **Returns (raw)**: `ApiResult[CreateThingTypeResponse, CreateThingTypeErrorBody]`
- **Error**: `CreateThingTypeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceAlreadyExistsException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingTypesRequest` | `amazon_iot_core/models/thing_types_request.py` |
| `ThingTypesRequestDict` | `amazon_iot_core/models/thing_types_request.py` |
| `CreateThingTypeResponse` | `amazon_iot_core/models/create_thing_type_response.py` |
| `CreateThingTypeErrorBody` | `amazon_iot_core/errors/create_thing_type_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.thing_types.delete_thing_type

- **Route**: `DELETE /thing-types/{thingTypeName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_thing_type(thing_type_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_type_name`
- **Params**: `thing_type_name` — path `thingTypeName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteThingTypeErrorBody]`
- **Error**: `DeleteThingTypeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteThingTypeErrorBody` | `amazon_iot_core/errors/delete_thing_type_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.thing_types.deprecate_thing_type

- **Route**: `POST /thing-types/{thingTypeName}/deprecate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deprecate_thing_type(thing_type_name: str, *, body: ThingTypesDeprecateRequest | ThingTypesDeprecateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_type_name`
- **Params**: `thing_type_name` — path `thingTypeName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeprecateThingTypeErrorBody]`
- **Error**: `DeprecateThingTypeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingTypesDeprecateRequest` | `amazon_iot_core/models/thing_types_deprecate_request.py` |
| `ThingTypesDeprecateRequestDict` | `amazon_iot_core/models/thing_types_deprecate_request.py` |
| `DeprecateThingTypeErrorBody` | `amazon_iot_core/errors/deprecate_thing_type_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.thing_types.describe_thing_type

- **Route**: `GET /thing-types/{thingTypeName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_thing_type(thing_type_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_type_name`
- **Params**: `thing_type_name` — path `thingTypeName`
- **Returns (parsed)**: `DescribeThingTypeResponse`
- **Returns (raw)**: `ApiResult[DescribeThingTypeResponse, DescribeThingTypeErrorBody]`
- **Error**: `DescribeThingTypeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeThingTypeResponse` | `amazon_iot_core/models/describe_thing_type_response.py` |
| `DescribeThingTypeErrorBody` | `amazon_iot_core/errors/describe_thing_type_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.thing_types.list_thing_types

- **Route**: `GET /thing-types`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_thing_types(*, next_token: str | None = None, max_results: int | None = None, thing_type_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `thing_type_name` — query `thingTypeName`
- **Returns (parsed)**: `ListThingTypesResponse`
- **Returns (raw)**: `ApiResult[ListThingTypesResponse, ListThingTypesErrorBody]`
- **Error**: `ListThingTypesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListThingTypesResponse` | `amazon_iot_core/models/list_thing_types_response.py` |
| `ListThingTypesErrorBody` | `amazon_iot_core/errors/list_thing_types_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.thing_types.update_thing_type

- **Route**: `PATCH /thing-types/{thingTypeName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_thing_type(thing_type_name: str, *, body: ThingTypesRequestUpdateThingType | ThingTypesRequestUpdateThingTypeDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_type_name`
- **Params**: `thing_type_name` — path `thingTypeName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateThingTypeErrorBody]`
- **Error**: `UpdateThingTypeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingTypesRequestUpdateThingType` | `amazon_iot_core/models/thing_types_request_update_thing_type.py` |
| `ThingTypesRequestUpdateThingTypeDict` | `amazon_iot_core/models/thing_types_request_update_thing_type.py` |
| `UpdateThingTypeErrorBody` | `amazon_iot_core/errors/update_thing_type_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

