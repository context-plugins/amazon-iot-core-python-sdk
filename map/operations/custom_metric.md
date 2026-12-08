<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomMetric — operations

Accessor: `client.custom_metric` · Source: `amazon_iot_core/apis/custom_metric.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_metric.create_custom_metric

- **Route**: `POST /custom-metric/{metricName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_custom_metric(metric_name: str, *, body: CustomMetricRequest | CustomMetricRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName` · `body` — JSON body
- **Returns (parsed)**: `CreateCustomMetricResponse`
- **Returns (raw)**: `ApiResult[CreateCustomMetricResponse, CreateCustomMetricErrorBody]`
- **Error**: `CreateCustomMetricErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomMetricRequest` | `amazon_iot_core/models/custom_metric_request.py` |
| `CustomMetricRequestDict` | `amazon_iot_core/models/custom_metric_request.py` |
| `CreateCustomMetricResponse` | `amazon_iot_core/models/create_custom_metric_response.py` |
| `CreateCustomMetricErrorBody` | `amazon_iot_core/errors/create_custom_metric_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.custom_metric.delete_custom_metric

- **Route**: `DELETE /custom-metric/{metricName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_custom_metric(metric_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCustomMetricErrorBody]`
- **Error**: `DeleteCustomMetricErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCustomMetricErrorBody` | `amazon_iot_core/errors/delete_custom_metric_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.custom_metric.describe_custom_metric

- **Route**: `GET /custom-metric/{metricName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_custom_metric(metric_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName`
- **Returns (parsed)**: `DescribeCustomMetricResponse`
- **Returns (raw)**: `ApiResult[DescribeCustomMetricResponse, DescribeCustomMetricErrorBody]`
- **Error**: `DescribeCustomMetricErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeCustomMetricResponse` | `amazon_iot_core/models/describe_custom_metric_response.py` |
| `DescribeCustomMetricErrorBody` | `amazon_iot_core/errors/describe_custom_metric_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.custom_metric.list_custom_metrics

- **Route**: `GET /custom-metrics`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_custom_metrics(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListCustomMetricsResponse`
- **Returns (raw)**: `ApiResult[ListCustomMetricsResponse, ListCustomMetricsErrorBody]`
- **Error**: `ListCustomMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCustomMetricsResponse` | `amazon_iot_core/models/list_custom_metrics_response.py` |
| `ListCustomMetricsErrorBody` | `amazon_iot_core/errors/list_custom_metrics_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.custom_metric.update_custom_metric

- **Route**: `PATCH /custom-metric/{metricName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_custom_metric(metric_name: str, *, body: CustomMetricRequestUpdateCustomMetric | CustomMetricRequestUpdateCustomMetricDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName` · `body` — JSON body
- **Returns (parsed)**: `UpdateCustomMetricResponse`
- **Returns (raw)**: `ApiResult[UpdateCustomMetricResponse, UpdateCustomMetricErrorBody]`
- **Error**: `UpdateCustomMetricErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CustomMetricRequestUpdateCustomMetric` | `amazon_iot_core/models/custom_metric_request_update_custom_metric.py` |
| `CustomMetricRequestUpdateCustomMetricDict` | `amazon_iot_core/models/custom_metric_request_update_custom_metric.py` |
| `UpdateCustomMetricResponse` | `amazon_iot_core/models/update_custom_metric_response.py` |
| `UpdateCustomMetricErrorBody` | `amazon_iot_core/errors/update_custom_metric_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

