<!-- Generated file — do not edit; regenerated with the SDK. -->

# FleetMetrics — operations

Accessor: `client.fleet_metrics` · Source: `amazon_iot_core/apis/fleet_metrics.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.fleet_metrics.list_fleet_metrics2

- **Route**: `GET /fleet-metrics`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_fleet_metrics2(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListFleetMetricsResponse`
- **Returns (raw)**: `ApiResult[ListFleetMetricsResponse, ListFleetMetrics2ErrorBody]`
- **Error**: `ListFleetMetrics2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFleetMetricsResponse` | `amazon_iot_core/models/list_fleet_metrics_response.py` |
| `ListFleetMetrics2ErrorBody` | `amazon_iot_core/errors/list_fleet_metrics2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

