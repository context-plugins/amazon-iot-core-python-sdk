<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobs — operations

Accessor: `client.jobs` · Source: `amazon_iot_core/apis/jobs.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobs.associate_targets_with_job

- **Route**: `POST /jobs/{jobId}/targets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_targets_with_job(job_id: str, *, namespace_id: str | None = None, body: JobsTargetsRequest | JobsTargetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `namespace_id` — query `namespaceId` · `body` — JSON body
- **Returns (parsed)**: `AssociateTargetsWithJobResponse`
- **Returns (raw)**: `ApiResult[AssociateTargetsWithJobResponse, AssociateTargetsWithJobErrorBody]`
- **Error**: `AssociateTargetsWithJobErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsTargetsRequest` | `amazon_iot_core/models/jobs_targets_request.py` |
| `JobsTargetsRequestDict` | `amazon_iot_core/models/jobs_targets_request.py` |
| `AssociateTargetsWithJobResponse` | `amazon_iot_core/models/associate_targets_with_job_response.py` |
| `AssociateTargetsWithJobErrorBody` | `amazon_iot_core/errors/associate_targets_with_job_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.cancel_job

- **Route**: `PUT /jobs/{jobId}/cancel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_job(job_id: str, *, force: bool | None = None, body: JobsCancelRequest | JobsCancelRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `force` — query · `body` — JSON body
- **Returns (parsed)**: `CancelJobResponse`
- **Returns (raw)**: `ApiResult[CancelJobResponse, CancelJobErrorBody]`
- **Error**: `CancelJobErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `LimitExceededException` [410] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsCancelRequest` | `amazon_iot_core/models/jobs_cancel_request.py` |
| `JobsCancelRequestDict` | `amazon_iot_core/models/jobs_cancel_request.py` |
| `CancelJobResponse` | `amazon_iot_core/models/cancel_job_response.py` |
| `CancelJobErrorBody` | `amazon_iot_core/errors/cancel_job_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.create_job

- **Route**: `PUT /jobs/{jobId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_job(job_id: str, *, body: JobsRequest | JobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `body` — JSON body
- **Returns (parsed)**: `CreateJobResponse`
- **Returns (raw)**: `ApiResult[CreateJobResponse, CreateJobErrorBody]`
- **Error**: `CreateJobErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsRequest` | `amazon_iot_core/models/jobs_request.py` |
| `JobsRequestDict` | `amazon_iot_core/models/jobs_request.py` |
| `CreateJobResponse` | `amazon_iot_core/models/create_job_response.py` |
| `CreateJobErrorBody` | `amazon_iot_core/errors/create_job_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.delete_job

- **Route**: `DELETE /jobs/{jobId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_job(job_id: str, *, force: bool | None = None, namespace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `force` — query · `namespace_id` — query `namespaceId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteJobErrorBody]`
- **Error**: `DeleteJobErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InvalidStateTransitionException` [409] · `LimitExceededException` [410] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobErrorBody` | `amazon_iot_core/errors/delete_job_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InvalidStateTransitionException` | `amazon_iot_core/models/invalid_state_transition_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.describe_job

- **Route**: `GET /jobs/{jobId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_job(job_id: str, *, before_substitution: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `before_substitution` — query `beforeSubstitution`
- **Returns (parsed)**: `DescribeJobResponse`
- **Returns (raw)**: `ApiResult[DescribeJobResponse, DescribeJobErrorBody]`
- **Error**: `DescribeJobErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobResponse` | `amazon_iot_core/models/describe_job_response.py` |
| `DescribeJobErrorBody` | `amazon_iot_core/errors/describe_job_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.describe_job_execution

- **Route**: `GET /things/{thingName}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_job_execution(job_id: str, thing_name: str, *, execution_number: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `thing_name`
- **Params**: `job_id` — path `jobId` · `thing_name` — path `thingName` · `execution_number` — query `executionNumber`
- **Returns (parsed)**: `DescribeJobExecutionResponse`
- **Returns (raw)**: `ApiResult[DescribeJobExecutionResponse, DescribeJobExecutionErrorBody]`
- **Error**: `DescribeJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobExecutionResponse` | `amazon_iot_core/models/describe_job_execution_response.py` |
| `DescribeJobExecutionErrorBody` | `amazon_iot_core/errors/describe_job_execution_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.get_job_document

- **Route**: `GET /jobs/{jobId}/job-document`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_job_document(job_id: str, *, before_substitution: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `before_substitution` — query `beforeSubstitution`
- **Returns (parsed)**: `GetJobDocumentResponse`
- **Returns (raw)**: `ApiResult[GetJobDocumentResponse, GetJobDocumentErrorBody]`
- **Error**: `GetJobDocumentErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobDocumentResponse` | `amazon_iot_core/models/get_job_document_response.py` |
| `GetJobDocumentErrorBody` | `amazon_iot_core/errors/get_job_document_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.list_job_executions_for_job

- **Route**: `GET /jobs/{jobId}/things`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_job_executions_for_job(job_id: str, *, status: StatusVariantKeydvkOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListJobExecutionsForJobResponse`
- **Returns (raw)**: `ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJobErrorBody]`
- **Error**: `ListJobExecutionsForJobErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusVariantKeydvkOrStr` | `amazon_iot_core/models/enums/status_variant_keydvk.py` |
| `ListJobExecutionsForJobResponse` | `amazon_iot_core/models/list_job_executions_for_job_response.py` |
| `ListJobExecutionsForJobErrorBody` | `amazon_iot_core/errors/list_job_executions_for_job_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.list_job_executions_for_thing

- **Route**: `GET /things/{thingName}/jobs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_job_executions_for_thing(thing_name: str, *, status: StatusVariantKeydvkOrStr | None = None, namespace_id: str | None = None, max_results: int | None = None, next_token: str | None = None, job_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `status` — query · `namespace_id` — query `namespaceId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `job_id` — query `jobId`
- **Returns (parsed)**: `ListJobExecutionsForThingResponse`
- **Returns (raw)**: `ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThingErrorBody]`
- **Error**: `ListJobExecutionsForThingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusVariantKeydvkOrStr` | `amazon_iot_core/models/enums/status_variant_keydvk.py` |
| `ListJobExecutionsForThingResponse` | `amazon_iot_core/models/list_job_executions_for_thing_response.py` |
| `ListJobExecutionsForThingErrorBody` | `amazon_iot_core/errors/list_job_executions_for_thing_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.list_jobs

- **Route**: `GET /jobs`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_jobs(*, status: StatusListJobsOrStr | None = None, target_selection: TargetSelectionListJobsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, thing_group_name: str | None = None, thing_group_id: str | None = None, namespace_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `target_selection` — query `targetSelection` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `thing_group_name` — query `thingGroupName` · `thing_group_id` — query `thingGroupId` · `namespace_id` — query `namespaceId`
- **Returns (parsed)**: `ListJobsResponse`
- **Returns (raw)**: `ApiResult[ListJobsResponse, ListJobsErrorBody]`
- **Error**: `ListJobsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListJobsOrStr` | `amazon_iot_core/models/enums/status_list_jobs.py` |
| `TargetSelectionListJobsOrStr` | `amazon_iot_core/models/enums/target_selection_list_jobs.py` |
| `ListJobsResponse` | `amazon_iot_core/models/list_jobs_response.py` |
| `ListJobsErrorBody` | `amazon_iot_core/errors/list_jobs_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.start_next_pending_job_execution

- **Route**: `PUT /things/{thingName}/jobs/$next`
- **Auth**: `sigv4`
- **Server**: `secondary_aws_io_t_jobs_api`
- **Signature**: `def start_next_pending_job_execution(thing_name: str, *, body: ThingsJobsNextRequest | ThingsJobsNextRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `body` — JSON body
- **Returns (parsed)**: `StartNextPendingJobExecutionResponse`
- **Returns (raw)**: `ApiResult[StartNextPendingJobExecutionResponse, StartNextPendingJobExecutionErrorBody]`
- **Error**: `StartNextPendingJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `CertificateValidationException` [400] · `ResourceNotFoundException` [404] · `DataJobsIotThrottlingException` [429] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsJobsNextRequest` | `amazon_iot_core/models/things_jobs_next_request.py` |
| `ThingsJobsNextRequestDict` | `amazon_iot_core/models/things_jobs_next_request.py` |
| `StartNextPendingJobExecutionResponse` | `amazon_iot_core/models/start_next_pending_job_execution_response.py` |
| `StartNextPendingJobExecutionErrorBody` | `amazon_iot_core/errors/start_next_pending_job_execution_error.py` |
| `CertificateValidationException` | `amazon_iot_core/models/certificate_validation_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `DataJobsIotThrottlingException` | `amazon_iot_core/models/data_jobs_iot_throttling_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.update_job

- **Route**: `PATCH /jobs/{jobId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_job(job_id: str, *, namespace_id: str | None = None, body: JobsRequestUpdateJob | JobsRequestUpdateJobDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path `jobId` · `namespace_id` — query `namespaceId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UpdateJobErrorBody]`
- **Error**: `UpdateJobErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobsRequestUpdateJob` | `amazon_iot_core/models/jobs_request_update_job.py` |
| `JobsRequestUpdateJobDict` | `amazon_iot_core/models/jobs_request_update_job.py` |
| `UpdateJobErrorBody` | `amazon_iot_core/errors/update_job_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.jobs.update_job_execution

- **Route**: `POST /things/{thingName}/jobs/{jobId}`
- **Auth**: `sigv4`
- **Server**: `secondary_aws_io_t_jobs_api`
- **Signature**: `def update_job_execution(job_id: str, thing_name: str, *, body: ThingsJobsRequest | ThingsJobsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`, `thing_name`
- **Params**: `job_id` — path `jobId` · `thing_name` — path `thingName` · `body` — JSON body
- **Returns (parsed)**: `UpdateJobExecutionResponse`
- **Returns (raw)**: `ApiResult[UpdateJobExecutionResponse, UpdateJobExecutionErrorBody]`
- **Error**: `UpdateJobExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `CertificateValidationException` [400] · `ResourceNotFoundException` [404] · `DataJobsIotInvalidStateTransitionException` [409] · `DataJobsIotThrottlingException` [429] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ThingsJobsRequest` | `amazon_iot_core/models/things_jobs_request.py` |
| `ThingsJobsRequestDict` | `amazon_iot_core/models/things_jobs_request.py` |
| `UpdateJobExecutionResponse` | `amazon_iot_core/models/update_job_execution_response.py` |
| `UpdateJobExecutionErrorBody` | `amazon_iot_core/errors/update_job_execution_error.py` |
| `CertificateValidationException` | `amazon_iot_core/models/certificate_validation_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `DataJobsIotInvalidStateTransitionException` | `amazon_iot_core/models/data_jobs_iot_invalid_state_transition_exception.py` |
| `DataJobsIotThrottlingException` | `amazon_iot_core/models/data_jobs_iot_throttling_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

