<!-- Generated file — do not edit; regenerated with the SDK. -->

# Detect — operations

Accessor: `client.detect` · Source: `amazon_iot_core/apis/detect.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.detect.cancel_detect_mitigation_actions_task

- **Route**: `PUT /detect/mitigationactions/tasks/{taskId}/cancel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_detect_mitigation_actions_task(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelDetectMitigationActionsTaskErrorBody]`
- **Error**: `CancelDetectMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelDetectMitigationActionsTaskErrorBody` | `amazon_iot_core/errors/cancel_detect_mitigation_actions_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.detect.describe_detect_mitigation_actions_task

- **Route**: `GET /detect/mitigationactions/tasks/{taskId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_detect_mitigation_actions_task(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `DescribeDetectMitigationActionsTaskResponse`
- **Returns (raw)**: `ApiResult[DescribeDetectMitigationActionsTaskResponse, DescribeDetectMitigationActionsTaskErrorBody]`
- **Error**: `DescribeDetectMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDetectMitigationActionsTaskResponse` | `amazon_iot_core/models/describe_detect_mitigation_actions_task_response.py` |
| `DescribeDetectMitigationActionsTaskErrorBody` | `amazon_iot_core/errors/describe_detect_mitigation_actions_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.detect.list_detect_mitigation_actions_executions

- **Route**: `GET /detect/mitigationactions/executions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_detect_mitigation_actions_executions(*, task_id: str | None = None, violation_id: str | None = None, thing_name: str | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `task_id` — query `taskId` · `violation_id` — query `violationId` · `thing_name` — query `thingName` · `start_time` — query `startTime` · `end_time` — query `endTime` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDetectMitigationActionsExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListDetectMitigationActionsExecutionsResponse, ListDetectMitigationActionsExecutionsErrorBody]`
- **Error**: `ListDetectMitigationActionsExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDetectMitigationActionsExecutionsResponse` | `amazon_iot_core/models/list_detect_mitigation_actions_executions_response.py` |
| `ListDetectMitigationActionsExecutionsErrorBody` | `amazon_iot_core/errors/list_detect_mitigation_actions_executions_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.detect.list_detect_mitigation_actions_tasks

- **Route**: `GET /detect/mitigationactions/tasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_detect_mitigation_actions_tasks(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `startTime` · `end_time` — query `endTime` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDetectMitigationActionsTasksResponse`
- **Returns (raw)**: `ApiResult[ListDetectMitigationActionsTasksResponse, ListDetectMitigationActionsTasksErrorBody]`
- **Error**: `ListDetectMitigationActionsTasksErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDetectMitigationActionsTasksResponse` | `amazon_iot_core/models/list_detect_mitigation_actions_tasks_response.py` |
| `ListDetectMitigationActionsTasksErrorBody` | `amazon_iot_core/errors/list_detect_mitigation_actions_tasks_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.detect.start_detect_mitigation_actions_task

- **Route**: `PUT /detect/mitigationactions/tasks/{taskId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_detect_mitigation_actions_task(task_id: str, *, body: DetectMitigationactionsTasksRequest | DetectMitigationactionsTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `body` — JSON body
- **Returns (parsed)**: `StartDetectMitigationActionsTaskResponse`
- **Returns (raw)**: `ApiResult[StartDetectMitigationActionsTaskResponse, StartDetectMitigationActionsTaskErrorBody]`
- **Error**: `StartDetectMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetectMitigationactionsTasksRequest` | `amazon_iot_core/models/detect_mitigationactions_tasks_request.py` |
| `DetectMitigationactionsTasksRequestDict` | `amazon_iot_core/models/detect_mitigationactions_tasks_request.py` |
| `StartDetectMitigationActionsTaskResponse` | `amazon_iot_core/models/start_detect_mitigation_actions_task_response.py` |
| `StartDetectMitigationActionsTaskErrorBody` | `amazon_iot_core/errors/start_detect_mitigation_actions_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

