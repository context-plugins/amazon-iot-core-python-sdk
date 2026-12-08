<!-- Generated file — do not edit; regenerated with the SDK. -->

# Indices — operations

Accessor: `client.indices` · Source: `amazon_iot_core/apis/indices.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.indices.describe_index

- **Route**: `GET /indices/{indexName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_index(index_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `index_name`
- **Params**: `index_name` — path `indexName`
- **Returns (parsed)**: `DescribeIndexResponse`
- **Returns (raw)**: `ApiResult[DescribeIndexResponse, DescribeIndexErrorBody]`
- **Error**: `DescribeIndexErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeIndexResponse` | `amazon_iot_core/models/describe_index_response.py` |
| `DescribeIndexErrorBody` | `amazon_iot_core/errors/describe_index_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.indices.get_buckets_aggregation

- **Route**: `POST /indices/buckets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_buckets_aggregation(*, body: IndicesBucketsRequest | IndicesBucketsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetBucketsAggregationResponse`
- **Returns (raw)**: `ApiResult[GetBucketsAggregationResponse, GetBucketsAggregationErrorBody]`
- **Error**: `GetBucketsAggregationErrorBody` — **Case A (typed)**
- **Error arms**: `IndexNotReadyException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesBucketsRequest` | `amazon_iot_core/models/indices_buckets_request.py` |
| `IndicesBucketsRequestDict` | `amazon_iot_core/models/indices_buckets_request.py` |
| `GetBucketsAggregationResponse` | `amazon_iot_core/models/get_buckets_aggregation_response.py` |
| `GetBucketsAggregationErrorBody` | `amazon_iot_core/errors/get_buckets_aggregation_error.py` |
| `IndexNotReadyException` | `amazon_iot_core/models/index_not_ready_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.indices.get_cardinality

- **Route**: `POST /indices/cardinality`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_cardinality(*, body: IndicesCardinalityRequest | IndicesCardinalityRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetCardinalityResponse`
- **Returns (raw)**: `ApiResult[GetCardinalityResponse, GetCardinalityErrorBody]`
- **Error**: `GetCardinalityErrorBody` — **Case A (typed)**
- **Error arms**: `IndexNotReadyException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesCardinalityRequest` | `amazon_iot_core/models/indices_cardinality_request.py` |
| `IndicesCardinalityRequestDict` | `amazon_iot_core/models/indices_cardinality_request.py` |
| `GetCardinalityResponse` | `amazon_iot_core/models/get_cardinality_response.py` |
| `GetCardinalityErrorBody` | `amazon_iot_core/errors/get_cardinality_error.py` |
| `IndexNotReadyException` | `amazon_iot_core/models/index_not_ready_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.indices.get_percentiles

- **Route**: `POST /indices/percentiles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_percentiles(*, body: IndicesPercentilesRequest | IndicesPercentilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetPercentilesResponse`
- **Returns (raw)**: `ApiResult[GetPercentilesResponse, GetPercentilesErrorBody]`
- **Error**: `GetPercentilesErrorBody` — **Case A (typed)**
- **Error arms**: `IndexNotReadyException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesPercentilesRequest` | `amazon_iot_core/models/indices_percentiles_request.py` |
| `IndicesPercentilesRequestDict` | `amazon_iot_core/models/indices_percentiles_request.py` |
| `GetPercentilesResponse` | `amazon_iot_core/models/get_percentiles_response.py` |
| `GetPercentilesErrorBody` | `amazon_iot_core/errors/get_percentiles_error.py` |
| `IndexNotReadyException` | `amazon_iot_core/models/index_not_ready_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.indices.get_statistics

- **Route**: `POST /indices/statistics`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_statistics(*, body: IndicesStatisticsRequest | IndicesStatisticsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `GetStatisticsResponse`
- **Returns (raw)**: `ApiResult[GetStatisticsResponse, GetStatisticsErrorBody]`
- **Error**: `GetStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `IndexNotReadyException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesStatisticsRequest` | `amazon_iot_core/models/indices_statistics_request.py` |
| `IndicesStatisticsRequestDict` | `amazon_iot_core/models/indices_statistics_request.py` |
| `GetStatisticsResponse` | `amazon_iot_core/models/get_statistics_response.py` |
| `GetStatisticsErrorBody` | `amazon_iot_core/errors/get_statistics_error.py` |
| `IndexNotReadyException` | `amazon_iot_core/models/index_not_ready_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.indices.list_indices

- **Route**: `GET /indices`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_indices(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListIndicesResponse`
- **Returns (raw)**: `ApiResult[ListIndicesResponse, ListIndicesErrorBody]`
- **Error**: `ListIndicesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIndicesResponse` | `amazon_iot_core/models/list_indices_response.py` |
| `ListIndicesErrorBody` | `amazon_iot_core/errors/list_indices_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.indices.search_index

- **Route**: `POST /indices/search`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def search_index(*, body: IndicesSearchRequest | IndicesSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SearchIndexResponse`
- **Returns (raw)**: `ApiResult[SearchIndexResponse, SearchIndexErrorBody]`
- **Error**: `SearchIndexErrorBody` — **Case A (typed)**
- **Error arms**: `IndexNotReadyException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IndicesSearchRequest` | `amazon_iot_core/models/indices_search_request.py` |
| `IndicesSearchRequestDict` | `amazon_iot_core/models/indices_search_request.py` |
| `SearchIndexResponse` | `amazon_iot_core/models/search_index_response.py` |
| `SearchIndexErrorBody` | `amazon_iot_core/errors/search_index_error.py` |
| `IndexNotReadyException` | `amazon_iot_core/models/index_not_ready_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

