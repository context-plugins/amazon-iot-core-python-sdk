<!-- Generated file — do not edit; regenerated with the SDK. -->

# Destinations — operations

Accessor: `client.destinations` · Source: `amazon_iot_core/apis/destinations.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.destinations.create_topic_rule_destination

- **Route**: `POST /destinations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_topic_rule_destination(*, body: DestinationsRequest | DestinationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateTopicRuleDestinationResponse`
- **Returns (raw)**: `ApiResult[CreateTopicRuleDestinationResponse, CreateTopicRuleDestinationErrorBody]`
- **Error**: `CreateTopicRuleDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DestinationsRequest` | `amazon_iot_core/models/destinations_request.py` |
| `DestinationsRequestDict` | `amazon_iot_core/models/destinations_request.py` |
| `CreateTopicRuleDestinationResponse` | `amazon_iot_core/models/create_topic_rule_destination_response.py` |
| `CreateTopicRuleDestinationErrorBody` | `amazon_iot_core/errors/create_topic_rule_destination_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.destinations.delete_destination

- **Route**: `DELETE /destinations/{Name}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_destination(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDestinationErrorBody]`
- **Error**: `DeleteDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDestinationErrorBody` | `amazon_iot_core/errors/delete_destination_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.destinations.delete_topic_rule_destination

- **Route**: `DELETE /destinations/{arn+}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_topic_rule_destination(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteTopicRuleDestinationErrorBody]`
- **Error**: `DeleteTopicRuleDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTopicRuleDestinationErrorBody` | `amazon_iot_core/errors/delete_topic_rule_destination_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.destinations.get_destination

- **Route**: `GET /destinations/{Name}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_destination(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `GetDestinationResponse`
- **Returns (raw)**: `ApiResult[GetDestinationResponse, GetDestinationErrorBody]`
- **Error**: `GetDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDestinationResponse` | `amazon_iot_core/models/get_destination_response.py` |
| `GetDestinationErrorBody` | `amazon_iot_core/errors/get_destination_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.destinations.get_topic_rule_destination

- **Route**: `GET /destinations/{arn+}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_topic_rule_destination(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path
- **Returns (parsed)**: `GetTopicRuleDestinationResponse`
- **Returns (raw)**: `ApiResult[GetTopicRuleDestinationResponse, GetTopicRuleDestinationErrorBody]`
- **Error**: `GetTopicRuleDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTopicRuleDestinationResponse` | `amazon_iot_core/models/get_topic_rule_destination_response.py` |
| `GetTopicRuleDestinationErrorBody` | `amazon_iot_core/errors/get_topic_rule_destination_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.destinations.list_topic_rule_destinations

- **Route**: `GET /destinations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_topic_rule_destinations(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListTopicRuleDestinationsResponse`
- **Returns (raw)**: `ApiResult[ListTopicRuleDestinationsResponse, ListTopicRuleDestinationsErrorBody]`
- **Error**: `ListTopicRuleDestinationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTopicRuleDestinationsResponse` | `amazon_iot_core/models/list_topic_rule_destinations_response.py` |
| `ListTopicRuleDestinationsErrorBody` | `amazon_iot_core/errors/list_topic_rule_destinations_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.destinations.update_destination

- **Route**: `PATCH /destinations/{Name}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_destination(name: str, *, body: DestinationsRequestUpdateDestination | DestinationsRequestUpdateDestinationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateDestinationErrorBody]`
- **Error**: `UpdateDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `AccessDeniedException` [403] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DestinationsRequestUpdateDestination` | `amazon_iot_core/models/destinations_request_update_destination.py` |
| `DestinationsRequestUpdateDestinationDict` | `amazon_iot_core/models/destinations_request_update_destination.py` |
| `UpdateDestinationErrorBody` | `amazon_iot_core/errors/update_destination_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_core/models/access_denied_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.destinations.update_topic_rule_destination

- **Route**: `PATCH /destinations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_topic_rule_destination(*, body: DestinationsRequestUpdateTopicRuleDestination | DestinationsRequestUpdateTopicRuleDestinationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateTopicRuleDestinationErrorBody]`
- **Error**: `UpdateTopicRuleDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DestinationsRequestUpdateTopicRuleDestination` | `amazon_iot_core/models/destinations_request_update_topic_rule_destination.py` |
| `DestinationsRequestUpdateTopicRuleDestinationDict` | `amazon_iot_core/models/destinations_request_update_topic_rule_destination.py` |
| `UpdateTopicRuleDestinationErrorBody` | `amazon_iot_core/errors/update_topic_rule_destination_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

