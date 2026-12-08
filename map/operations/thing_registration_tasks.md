<!-- Generated file — do not edit; regenerated with the SDK. -->

# ThingRegistrationTasks — operations

Accessor: `client.thing_registration_tasks` · Source: `amazon_iot_core/apis/thing_registration_tasks.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.thing_registration_tasks.describe_thing_registration_task

- **Route**: `GET /thing-registration-tasks/{taskId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_thing_registration_task(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `DescribeThingRegistrationTaskResponse`
- **Returns (raw)**: `ApiResult[DescribeThingRegistrationTaskResponse, DescribeThingRegistrationTaskErrorBody]`
- **Error**: `DescribeThingRegistrationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeThingRegistrationTaskResponse` | `amazon_iot_core/models/describe_thing_registration_task_response.py` |
| `DescribeThingRegistrationTaskErrorBody` | `amazon_iot_core/errors/describe_thing_registration_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.thing_registration_tasks.list_thing_registration_task_reports

- **Route**: `GET /thing-registration-tasks/{taskId}/reports`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_thing_registration_task_reports(task_id: str, report_type: ReportTypeListThingRegistrationTaskReportsOrStr, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`, `report_type`
- **Params**: `task_id` — path `taskId` · `report_type` — query `reportType` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListThingRegistrationTaskReportsResponse`
- **Returns (raw)**: `ApiResult[ListThingRegistrationTaskReportsResponse, ListThingRegistrationTaskReportsErrorBody]`
- **Error**: `ListThingRegistrationTaskReportsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ReportTypeListThingRegistrationTaskReportsOrStr` | `amazon_iot_core/models/enums/report_type_list_thing_registration_task_reports.py` |
| `ListThingRegistrationTaskReportsResponse` | `amazon_iot_core/models/list_thing_registration_task_reports_response.py` |
| `ListThingRegistrationTaskReportsErrorBody` | `amazon_iot_core/errors/list_thing_registration_task_reports_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.thing_registration_tasks.list_thing_registration_tasks

- **Route**: `GET /thing-registration-tasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_thing_registration_tasks(*, next_token: str | None = None, max_results: int | None = None, status: StatusListThingRegistrationTasksOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `status` — query
- **Returns (parsed)**: `ListThingRegistrationTasksResponse`
- **Returns (raw)**: `ApiResult[ListThingRegistrationTasksResponse, ListThingRegistrationTasksErrorBody]`
- **Error**: `ListThingRegistrationTasksErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListThingRegistrationTasksOrStr` | `amazon_iot_core/models/enums/status_list_thing_registration_tasks.py` |
| `ListThingRegistrationTasksResponse` | `amazon_iot_core/models/list_thing_registration_tasks_response.py` |
| `ListThingRegistrationTasksErrorBody` | `amazon_iot_core/errors/list_thing_registration_tasks_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.thing_registration_tasks.start_thing_registration_task

- **Route**: `POST /thing-registration-tasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_thing_registration_task(*, body: ThingRegistrationTasksRequest | ThingRegistrationTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartThingRegistrationTaskResponse`
- **Returns (raw)**: `ApiResult[StartThingRegistrationTaskResponse, StartThingRegistrationTaskErrorBody]`
- **Error**: `StartThingRegistrationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingRegistrationTasksRequest` | `amazon_iot_core/models/thing_registration_tasks_request.py` |
| `ThingRegistrationTasksRequestDict` | `amazon_iot_core/models/thing_registration_tasks_request.py` |
| `StartThingRegistrationTaskResponse` | `amazon_iot_core/models/start_thing_registration_task_response.py` |
| `StartThingRegistrationTaskErrorBody` | `amazon_iot_core/errors/start_thing_registration_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.thing_registration_tasks.stop_thing_registration_task

- **Route**: `PUT /thing-registration-tasks/{taskId}/cancel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_thing_registration_task(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopThingRegistrationTaskErrorBody]`
- **Error**: `StopThingRegistrationTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopThingRegistrationTaskErrorBody` | `amazon_iot_core/errors/stop_thing_registration_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

