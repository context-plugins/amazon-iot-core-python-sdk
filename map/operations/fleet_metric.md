<!-- Generated file — do not edit; regenerated with the SDK. -->

# FleetMetric — operations

Accessor: `client.fleet_metric` · Source: `amazon_iot_core/apis/fleet_metric.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fleet_metric.create_fleet_metric

- **Route**: `PUT /fleet-metric/{metricName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_fleet_metric(metric_name: str, *, body: FleetMetricRequest | FleetMetricRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName` · `body` — JSON body
- **Returns (parsed)**: `CreateFleetMetricResponse`
- **Returns (raw)**: `ApiResult[CreateFleetMetricResponse, CreateFleetMetricErrorBody]`
- **Error**: `CreateFleetMetricErrorBody` — **Case A (typed)**
- **Error arms**: `IndexNotReadyException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FleetMetricRequest` | `amazon_iot_core/models/fleet_metric_request.py` |
| `FleetMetricRequestDict` | `amazon_iot_core/models/fleet_metric_request.py` |
| `CreateFleetMetricResponse` | `amazon_iot_core/models/create_fleet_metric_response.py` |
| `CreateFleetMetricErrorBody` | `amazon_iot_core/errors/create_fleet_metric_error.py` |
| `IndexNotReadyException` | `amazon_iot_core/models/index_not_ready_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.fleet_metric.delete_fleet_metric

- **Route**: `DELETE /fleet-metric/{metricName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_fleet_metric(metric_name: str, *, expected_version: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName` · `expected_version` — query `expectedVersion`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteFleetMetricErrorBody]`
- **Error**: `DeleteFleetMetricErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `VersionConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFleetMetricErrorBody` | `amazon_iot_core/errors/delete_fleet_metric_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.fleet_metric.describe_fleet_metric

- **Route**: `GET /fleet-metric/{metricName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_fleet_metric(metric_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName`
- **Returns (parsed)**: `DescribeFleetMetricResponse`
- **Returns (raw)**: `ApiResult[DescribeFleetMetricResponse, DescribeFleetMetricErrorBody]`
- **Error**: `DescribeFleetMetricErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeFleetMetricResponse` | `amazon_iot_core/models/describe_fleet_metric_response.py` |
| `DescribeFleetMetricErrorBody` | `amazon_iot_core/errors/describe_fleet_metric_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.fleet_metric.list_fleet_metrics

- **Route**: `GET /fleet-metrics`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_fleet_metrics(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListFleetMetricsResponse`
- **Returns (raw)**: `ApiResult[ListFleetMetricsResponse, ListFleetMetricsErrorBody]`
- **Error**: `ListFleetMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFleetMetricsResponse` | `amazon_iot_core/models/list_fleet_metrics_response.py` |
| `ListFleetMetricsErrorBody` | `amazon_iot_core/errors/list_fleet_metrics_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.fleet_metric.update_fleet_metric

- **Route**: `PATCH /fleet-metric/{metricName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_fleet_metric(metric_name: str, *, body: FleetMetricRequestUpdateFleetMetric | FleetMetricRequestUpdateFleetMetricDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `metric_name`
- **Params**: `metric_name` — path `metricName` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateFleetMetricErrorBody]`
- **Error**: `UpdateFleetMetricErrorBody` — **Case A (typed)**
- **Error arms**: `IndexNotReadyException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `VersionConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FleetMetricRequestUpdateFleetMetric` | `amazon_iot_core/models/fleet_metric_request_update_fleet_metric.py` |
| `FleetMetricRequestUpdateFleetMetricDict` | `amazon_iot_core/models/fleet_metric_request_update_fleet_metric.py` |
| `UpdateFleetMetricErrorBody` | `amazon_iot_core/errors/update_fleet_metric_error.py` |
| `IndexNotReadyException` | `amazon_iot_core/models/index_not_ready_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

