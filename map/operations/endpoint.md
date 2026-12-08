<!-- Generated file — do not edit; regenerated with the SDK. -->

# Endpoint — operations

Accessor: `client.endpoint` · Source: `amazon_iot_core/apis/endpoint.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.endpoint.describe_endpoint

- **Route**: `GET /endpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_endpoint(*, endpoint_type: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `endpoint_type` — query `endpointType`
- **Returns (parsed)**: `DescribeEndpointResponse`
- **Returns (raw)**: `ApiResult[DescribeEndpointResponse, DescribeEndpointErrorBody]`
- **Error**: `DescribeEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeEndpointResponse` | `amazon_iot_core/models/describe_endpoint_response.py` |
| `DescribeEndpointErrorBody` | `amazon_iot_core/errors/describe_endpoint_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

