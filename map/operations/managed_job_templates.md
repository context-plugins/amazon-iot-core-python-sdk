<!-- Generated file — do not edit; regenerated with the SDK. -->

# ManagedJobTemplates — operations

Accessor: `client.managed_job_templates` · Source: `amazon_iot_core/apis/managed_job_templates.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.managed_job_templates.describe_managed_job_template

- **Route**: `GET /managed-job-templates/{templateName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_managed_job_template(template_name: str, *, template_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `template_version` — query `templateVersion`
- **Returns (parsed)**: `DescribeManagedJobTemplateResponse`
- **Returns (raw)**: `ApiResult[DescribeManagedJobTemplateResponse, DescribeManagedJobTemplateErrorBody]`
- **Error**: `DescribeManagedJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeManagedJobTemplateResponse` | `amazon_iot_core/models/describe_managed_job_template_response.py` |
| `DescribeManagedJobTemplateErrorBody` | `amazon_iot_core/errors/describe_managed_job_template_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.managed_job_templates.list_managed_job_templates

- **Route**: `GET /managed-job-templates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_managed_job_templates(*, template_name: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `template_name` — query `templateName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListManagedJobTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListManagedJobTemplatesResponse, ListManagedJobTemplatesErrorBody]`
- **Error**: `ListManagedJobTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListManagedJobTemplatesResponse` | `amazon_iot_core/models/list_managed_job_templates_response.py` |
| `ListManagedJobTemplatesErrorBody` | `amazon_iot_core/errors/list_managed_job_templates_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

