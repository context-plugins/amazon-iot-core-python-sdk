<!-- Generated file — do not edit; regenerated with the SDK. -->

# JobTemplates — operations

Accessor: `client.job_templates` · Source: `amazon_iot_core/apis/job_templates.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.job_templates.create_job_template

- **Route**: `PUT /job-templates/{jobTemplateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_job_template(job_template_id: str, *, body: JobTemplatesRequest | JobTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_template_id`
- **Params**: `job_template_id` — path `jobTemplateId` · `body` — JSON body
- **Returns (parsed)**: `CreateJobTemplateResponse`
- **Returns (raw)**: `ApiResult[CreateJobTemplateResponse, CreateJobTemplateErrorBody]`
- **Error**: `CreateJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobTemplatesRequest` | `amazon_iot_core/models/job_templates_request.py` |
| `JobTemplatesRequestDict` | `amazon_iot_core/models/job_templates_request.py` |
| `CreateJobTemplateResponse` | `amazon_iot_core/models/create_job_template_response.py` |
| `CreateJobTemplateErrorBody` | `amazon_iot_core/errors/create_job_template_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.job_templates.delete_job_template

- **Route**: `DELETE /job-templates/{jobTemplateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_job_template(job_template_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_template_id`
- **Params**: `job_template_id` — path `jobTemplateId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteJobTemplateErrorBody]`
- **Error**: `DeleteJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobTemplateErrorBody` | `amazon_iot_core/errors/delete_job_template_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.job_templates.describe_job_template

- **Route**: `GET /job-templates/{jobTemplateId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_job_template(job_template_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_template_id`
- **Params**: `job_template_id` — path `jobTemplateId`
- **Returns (parsed)**: `DescribeJobTemplateResponse`
- **Returns (raw)**: `ApiResult[DescribeJobTemplateResponse, DescribeJobTemplateErrorBody]`
- **Error**: `DescribeJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobTemplateResponse` | `amazon_iot_core/models/describe_job_template_response.py` |
| `DescribeJobTemplateErrorBody` | `amazon_iot_core/errors/describe_job_template_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.job_templates.list_job_templates

- **Route**: `GET /job-templates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_job_templates(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListJobTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListJobTemplatesResponse, ListJobTemplatesErrorBody]`
- **Error**: `ListJobTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobTemplatesResponse` | `amazon_iot_core/models/list_job_templates_response.py` |
| `ListJobTemplatesErrorBody` | `amazon_iot_core/errors/list_job_templates_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

