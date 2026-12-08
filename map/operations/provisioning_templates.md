<!-- Generated file — do not edit; regenerated with the SDK. -->

# ProvisioningTemplates — operations

Accessor: `client.provisioning_templates` · Source: `amazon_iot_core/apis/provisioning_templates.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.provisioning_templates.create_provisioning_claim

- **Route**: `POST /provisioning-templates/{templateName}/provisioning-claim`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_provisioning_claim(template_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName`
- **Returns (parsed)**: `CreateProvisioningClaimResponse`
- **Returns (raw)**: `ApiResult[CreateProvisioningClaimResponse, CreateProvisioningClaimErrorBody]`
- **Error**: `CreateProvisioningClaimErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateProvisioningClaimResponse` | `amazon_iot_core/models/create_provisioning_claim_response.py` |
| `CreateProvisioningClaimErrorBody` | `amazon_iot_core/errors/create_provisioning_claim_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.provisioning_templates.create_provisioning_template

- **Route**: `POST /provisioning-templates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_provisioning_template(*, body: ProvisioningTemplatesRequest | ProvisioningTemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateProvisioningTemplateResponse`
- **Returns (raw)**: `ApiResult[CreateProvisioningTemplateResponse, CreateProvisioningTemplateErrorBody]`
- **Error**: `CreateProvisioningTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProvisioningTemplatesRequest` | `amazon_iot_core/models/provisioning_templates_request.py` |
| `ProvisioningTemplatesRequestDict` | `amazon_iot_core/models/provisioning_templates_request.py` |
| `CreateProvisioningTemplateResponse` | `amazon_iot_core/models/create_provisioning_template_response.py` |
| `CreateProvisioningTemplateErrorBody` | `amazon_iot_core/errors/create_provisioning_template_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.provisioning_templates.create_provisioning_template_version

- **Route**: `POST /provisioning-templates/{templateName}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_provisioning_template_version(template_name: str, *, set_as_default: bool | None = None, body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `set_as_default` — query `setAsDefault` · `body` — JSON body
- **Returns (parsed)**: `CreateProvisioningTemplateVersionResponse`
- **Returns (raw)**: `ApiResult[CreateProvisioningTemplateVersionResponse, CreateProvisioningTemplateVersionErrorBody]`
- **Error**: `CreateProvisioningTemplateVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ConflictingResourceUpdateException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProvisioningTemplatesVersionsRequest` | `amazon_iot_core/models/provisioning_templates_versions_request.py` |
| `ProvisioningTemplatesVersionsRequestDict` | `amazon_iot_core/models/provisioning_templates_versions_request.py` |
| `CreateProvisioningTemplateVersionResponse` | `amazon_iot_core/models/create_provisioning_template_version_response.py` |
| `CreateProvisioningTemplateVersionErrorBody` | `amazon_iot_core/errors/create_provisioning_template_version_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.provisioning_templates.delete_provisioning_template

- **Route**: `DELETE /provisioning-templates/{templateName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_provisioning_template(template_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteProvisioningTemplateErrorBody]`
- **Error**: `DeleteProvisioningTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ConflictingResourceUpdateException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProvisioningTemplateErrorBody` | `amazon_iot_core/errors/delete_provisioning_template_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.provisioning_templates.delete_provisioning_template_version

- **Route**: `DELETE /provisioning-templates/{templateName}/versions/{versionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_provisioning_template_version(template_name: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`, `version_id`
- **Params**: `template_name` — path `templateName` · `version_id` — path `versionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteProvisioningTemplateVersionErrorBody]`
- **Error**: `DeleteProvisioningTemplateVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ConflictingResourceUpdateException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProvisioningTemplateVersionErrorBody` | `amazon_iot_core/errors/delete_provisioning_template_version_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.provisioning_templates.describe_provisioning_template

- **Route**: `GET /provisioning-templates/{templateName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_provisioning_template(template_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName`
- **Returns (parsed)**: `DescribeProvisioningTemplateResponse`
- **Returns (raw)**: `ApiResult[DescribeProvisioningTemplateResponse, DescribeProvisioningTemplateErrorBody]`
- **Error**: `DescribeProvisioningTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeProvisioningTemplateResponse` | `amazon_iot_core/models/describe_provisioning_template_response.py` |
| `DescribeProvisioningTemplateErrorBody` | `amazon_iot_core/errors/describe_provisioning_template_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.provisioning_templates.describe_provisioning_template_version

- **Route**: `GET /provisioning-templates/{templateName}/versions/{versionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_provisioning_template_version(template_name: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`, `version_id`
- **Params**: `template_name` — path `templateName` · `version_id` — path `versionId`
- **Returns (parsed)**: `DescribeProvisioningTemplateVersionResponse`
- **Returns (raw)**: `ApiResult[DescribeProvisioningTemplateVersionResponse, DescribeProvisioningTemplateVersionErrorBody]`
- **Error**: `DescribeProvisioningTemplateVersionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeProvisioningTemplateVersionResponse` | `amazon_iot_core/models/describe_provisioning_template_version_response.py` |
| `DescribeProvisioningTemplateVersionErrorBody` | `amazon_iot_core/errors/describe_provisioning_template_version_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.provisioning_templates.list_provisioning_template_versions

- **Route**: `GET /provisioning-templates/{templateName}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_provisioning_template_versions(template_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListProvisioningTemplateVersionsResponse`
- **Returns (raw)**: `ApiResult[ListProvisioningTemplateVersionsResponse, ListProvisioningTemplateVersionsErrorBody]`
- **Error**: `ListProvisioningTemplateVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProvisioningTemplateVersionsResponse` | `amazon_iot_core/models/list_provisioning_template_versions_response.py` |
| `ListProvisioningTemplateVersionsErrorBody` | `amazon_iot_core/errors/list_provisioning_template_versions_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.provisioning_templates.list_provisioning_templates

- **Route**: `GET /provisioning-templates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_provisioning_templates(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListProvisioningTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListProvisioningTemplatesResponse, ListProvisioningTemplatesErrorBody]`
- **Error**: `ListProvisioningTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProvisioningTemplatesResponse` | `amazon_iot_core/models/list_provisioning_templates_response.py` |
| `ListProvisioningTemplatesErrorBody` | `amazon_iot_core/errors/list_provisioning_templates_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.provisioning_templates.update_provisioning_template

- **Route**: `PATCH /provisioning-templates/{templateName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_provisioning_template(template_name: str, *, body: ProvisioningTemplatesRequestUpdateProvisioningTemplate | ProvisioningTemplatesRequestUpdateProvisioningTemplateDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateProvisioningTemplateErrorBody]`
- **Error**: `UpdateProvisioningTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ConflictingResourceUpdateException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProvisioningTemplatesRequestUpdateProvisioningTemplate` | `amazon_iot_core/models/provisioning_templates_request_update_provisioning_template.py` |
| `ProvisioningTemplatesRequestUpdateProvisioningTemplateDict` | `amazon_iot_core/models/provisioning_templates_request_update_provisioning_template.py` |
| `UpdateProvisioningTemplateErrorBody` | `amazon_iot_core/errors/update_provisioning_template_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

