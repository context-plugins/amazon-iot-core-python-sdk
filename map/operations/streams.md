<!-- Generated file — do not edit; regenerated with the SDK. -->

# Streams — operations

Accessor: `client.streams` · Source: `amazon_iot_core/apis/streams.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.streams.create_stream

- **Route**: `POST /streams/{streamId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_stream(stream_id: str, *, body: StreamsRequest | StreamsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stream_id`
- **Params**: `stream_id` — path `streamId` · `body` — JSON body
- **Returns (parsed)**: `CreateStreamResponse`
- **Returns (raw)**: `ApiResult[CreateStreamResponse, CreateStreamErrorBody]`
- **Error**: `CreateStreamErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamsRequest` | `amazon_iot_core/models/streams_request.py` |
| `StreamsRequestDict` | `amazon_iot_core/models/streams_request.py` |
| `CreateStreamResponse` | `amazon_iot_core/models/create_stream_response.py` |
| `CreateStreamErrorBody` | `amazon_iot_core/errors/create_stream_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.streams.delete_stream

- **Route**: `DELETE /streams/{streamId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_stream(stream_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stream_id`
- **Params**: `stream_id` — path `streamId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteStreamErrorBody]`
- **Error**: `DeleteStreamErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `DeleteConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStreamErrorBody` | `amazon_iot_core/errors/delete_stream_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `DeleteConflictException` | `amazon_iot_core/models/delete_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.streams.describe_stream

- **Route**: `GET /streams/{streamId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_stream(stream_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stream_id`
- **Params**: `stream_id` — path `streamId`
- **Returns (parsed)**: `DescribeStreamResponse`
- **Returns (raw)**: `ApiResult[DescribeStreamResponse, DescribeStreamErrorBody]`
- **Error**: `DescribeStreamErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeStreamResponse` | `amazon_iot_core/models/describe_stream_response.py` |
| `DescribeStreamErrorBody` | `amazon_iot_core/errors/describe_stream_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.streams.list_streams

- **Route**: `GET /streams`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_streams(*, max_results: int | None = None, next_token: str | None = None, is_ascending_order: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `is_ascending_order` — query `isAscendingOrder`
- **Returns (parsed)**: `ListStreamsResponse`
- **Returns (raw)**: `ApiResult[ListStreamsResponse, ListStreamsErrorBody]`
- **Error**: `ListStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStreamsResponse` | `amazon_iot_core/models/list_streams_response.py` |
| `ListStreamsErrorBody` | `amazon_iot_core/errors/list_streams_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.streams.update_stream

- **Route**: `PUT /streams/{streamId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_stream(stream_id: str, *, body: StreamsRequestUpdateStream | StreamsRequestUpdateStreamDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stream_id`
- **Params**: `stream_id` — path `streamId` · `body` — JSON body
- **Returns (parsed)**: `UpdateStreamResponse`
- **Returns (raw)**: `ApiResult[UpdateStreamResponse, UpdateStreamErrorBody]`
- **Error**: `UpdateStreamErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamsRequestUpdateStream` | `amazon_iot_core/models/streams_request_update_stream.py` |
| `StreamsRequestUpdateStreamDict` | `amazon_iot_core/models/streams_request_update_stream.py` |
| `UpdateStreamResponse` | `amazon_iot_core/models/update_stream_response.py` |
| `UpdateStreamErrorBody` | `amazon_iot_core/errors/update_stream_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

