<!-- Generated file — do not edit; regenerated with the SDK. -->

# MetricValues — operations

Accessor: `client.metric_values` · Source: `amazon_iot_core/apis/metric_values.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metric_values.list_metric_values

- **Route**: `GET /metric-values`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_metric_values(thing_name: str, metric_name: str, start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, dimension_name: str | None = None, dimension_value_operator: DimensionValueOperatorOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`, `metric_name`, `start_time`, `end_time`
- **Params**: `thing_name` — query `thingName` · `metric_name` — query `metricName` · `start_time` — query `startTime` · `end_time` — query `endTime` · `dimension_name` — query `dimensionName` · `dimension_value_operator` — query `dimensionValueOperator` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListMetricValuesResponse`
- **Returns (raw)**: `ApiResult[ListMetricValuesResponse, ListMetricValuesErrorBody]`
- **Error**: `ListMetricValuesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DimensionValueOperatorOrStr` | `amazon_iot_core/models/enums/dimension_value_operator.py` |
| `ListMetricValuesResponse` | `amazon_iot_core/models/list_metric_values_response.py` |
| `ListMetricValuesErrorBody` | `amazon_iot_core/errors/list_metric_values_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

