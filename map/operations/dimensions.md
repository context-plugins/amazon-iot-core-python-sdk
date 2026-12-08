<!-- Generated file — do not edit; regenerated with the SDK. -->

# Dimensions — operations

Accessor: `client.dimensions` · Source: `amazon_iot_core/apis/dimensions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.dimensions.create_dimension

- **Route**: `POST /dimensions/{name}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_dimension(name: str, *, body: DimensionsRequest | DimensionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `body` — JSON body
- **Returns (parsed)**: `CreateDimensionResponse`
- **Returns (raw)**: `ApiResult[CreateDimensionResponse, CreateDimensionErrorBody]`
- **Error**: `CreateDimensionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DimensionsRequest` | `amazon_iot_core/models/dimensions_request.py` |
| `DimensionsRequestDict` | `amazon_iot_core/models/dimensions_request.py` |
| `CreateDimensionResponse` | `amazon_iot_core/models/create_dimension_response.py` |
| `CreateDimensionErrorBody` | `amazon_iot_core/errors/create_dimension_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.dimensions.delete_dimension

- **Route**: `DELETE /dimensions/{name}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_dimension(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDimensionErrorBody]`
- **Error**: `DeleteDimensionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDimensionErrorBody` | `amazon_iot_core/errors/delete_dimension_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.dimensions.describe_dimension

- **Route**: `GET /dimensions/{name}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_dimension(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `DescribeDimensionResponse`
- **Returns (raw)**: `ApiResult[DescribeDimensionResponse, DescribeDimensionErrorBody]`
- **Error**: `DescribeDimensionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDimensionResponse` | `amazon_iot_core/models/describe_dimension_response.py` |
| `DescribeDimensionErrorBody` | `amazon_iot_core/errors/describe_dimension_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.dimensions.list_dimensions

- **Route**: `GET /dimensions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_dimensions(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDimensionsResponse`
- **Returns (raw)**: `ApiResult[ListDimensionsResponse, ListDimensionsErrorBody]`
- **Error**: `ListDimensionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDimensionsResponse` | `amazon_iot_core/models/list_dimensions_response.py` |
| `ListDimensionsErrorBody` | `amazon_iot_core/errors/list_dimensions_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.dimensions.update_dimension

- **Route**: `PATCH /dimensions/{name}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_dimension(name: str, *, body: DimensionsRequestUpdateDimension | DimensionsRequestUpdateDimensionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateDimensionResponse`
- **Returns (raw)**: `ApiResult[UpdateDimensionResponse, UpdateDimensionErrorBody]`
- **Error**: `UpdateDimensionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DimensionsRequestUpdateDimension` | `amazon_iot_core/models/dimensions_request_update_dimension.py` |
| `DimensionsRequestUpdateDimensionDict` | `amazon_iot_core/models/dimensions_request_update_dimension.py` |
| `UpdateDimensionResponse` | `amazon_iot_core/models/update_dimension_response.py` |
| `UpdateDimensionErrorBody` | `amazon_iot_core/errors/update_dimension_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

