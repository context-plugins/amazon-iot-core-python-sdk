<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_iot_core/apis/tags.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.list_tags_for_resource

- **Route**: `GET /tags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_iot_core/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_iot_core/errors/list_tags_for_resource_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.tags.list_tags_for_resource_aws_io_t_tags_api

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def list_tags_for_resource_aws_io_t_tags_api(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `ApiIotdeviceadvisorListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ApiIotdeviceadvisorListTagsForResourceResponse, ListTagsForResourceAwsIoTTagsApiErrorBody]`
- **Error**: `ListTagsForResourceAwsIoTTagsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorResourceNotFoundException` [404] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiIotdeviceadvisorListTagsForResourceResponse` | `amazon_iot_core/models/api_iotdeviceadvisor_list_tags_for_resource_response.py` |
| `ListTagsForResourceAwsIoTTagsApiErrorBody` | `amazon_iot_core/errors/list_tags_for_resource_aws_io_t_tags_api_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorResourceNotFoundException` | `amazon_iot_core/models/api_iotdeviceadvisor_resource_not_found_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.tags.list_tags_for_resource_aws_io_t_tags_api_post

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_tags_for_resource_aws_io_t_tags_api_post(x_amz_target: XAmzTargetAwsIoTTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceAwsIoTTagsApiPostErrorBody]`
- **Error**: `ListTagsForResourceAwsIoTTagsApiPostErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsIoTTagsApiOrStr` | `amazon_iot_core/models/enums/x_amz_target_aws_io_t_tags_api.py` |
| `ListTagsForResourceAwsIoTTagsApiPostErrorBody` | `amazon_iot_core/errors/list_tags_for_resource_aws_io_t_tags_api_post_error.py` |

### client.tags.tag_resource

- **Route**: `POST /tags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(*, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_iot_core/models/tags_request.py` |
| `TagsRequestDict` | `amazon_iot_core/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_iot_core/errors/tag_resource_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.tags.tag_resource_aws_io_t_tags_api

- **Route**: `POST /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def tag_resource_aws_io_t_tags_api(resource_arn: str, *, body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceAwsIoTTagsApiErrorBody]`
- **Error**: `TagResourceAwsIoTTagsApiErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorResourceNotFoundException` [404] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequestTagResource` | `amazon_iot_core/models/tags_request_tag_resource.py` |
| `TagsRequestTagResourceDict` | `amazon_iot_core/models/tags_request_tag_resource.py` |
| `TagResourceAwsIoTTagsApiErrorBody` | `amazon_iot_core/errors/tag_resource_aws_io_t_tags_api_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorResourceNotFoundException` | `amazon_iot_core/models/api_iotdeviceadvisor_resource_not_found_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.tags.untag_resource

- **Route**: `DELETE /tags`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — query `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotwirelessValidationException` [400] · `ApiIotwirelessResourceNotFoundException` [404] · `ApiIotwirelessConflictException` [409] · `ApiIotwirelessThrottlingException` [429] · `ApiIotwirelessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_iot_core/errors/untag_resource_error.py` |
| `ApiIotwirelessValidationException` | `amazon_iot_core/models/api_iotwireless_validation_exception.py` |
| `ApiIotwirelessResourceNotFoundException` | `amazon_iot_core/models/api_iotwireless_resource_not_found_exception.py` |
| `ApiIotwirelessConflictException` | `amazon_iot_core/models/api_iotwireless_conflict_exception.py` |
| `ApiIotwirelessThrottlingException` | `amazon_iot_core/models/api_iotwireless_throttling_exception.py` |
| `ApiIotwirelessInternalServerException` | `amazon_iot_core/models/api_iotwireless_internal_server_exception.py` |

### client.tags.untag_resource1

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def untag_resource1(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResource1ErrorBody]`
- **Error**: `UntagResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorResourceNotFoundException` [404] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResource1ErrorBody` | `amazon_iot_core/errors/untag_resource1_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorResourceNotFoundException` | `amazon_iot_core/models/api_iotdeviceadvisor_resource_not_found_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

