<!-- Generated file — do not edit; regenerated with the SDK. -->

# Versions — operations

Accessor: `client.versions` · Source: `amazon_iot_core/apis/versions.py` · 14 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.versions.create_package_version

- **Route**: `PUT /packages/{packageName}/versions/{versionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_package_version(package_name: str, version_name: str, *, client_token: str | None = None, body: PackagesVersionsRequest | PackagesVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`, `version_name`
- **Params**: `package_name` — path `packageName` · `version_name` — path `versionName` · `client_token` — query `clientToken` · `body` — JSON body
- **Returns (parsed)**: `CreatePackageVersionResponse`
- **Returns (raw)**: `ApiResult[CreatePackageVersionResponse, CreatePackageVersionErrorBody]`
- **Error**: `CreatePackageVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesVersionsRequest` | `amazon_iot_core/models/packages_versions_request.py` |
| `PackagesVersionsRequestDict` | `amazon_iot_core/models/packages_versions_request.py` |
| `CreatePackageVersionResponse` | `amazon_iot_core/models/create_package_version_response.py` |
| `CreatePackageVersionErrorBody` | `amazon_iot_core/errors/create_package_version_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iot_core/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.versions.create_policy_version2

- **Route**: `POST /policies/{policyName}/version`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_policy_version2(policy_name: str, *, set_as_default: bool | None = None, body: PoliciesVersionRequest | PoliciesVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName` · `set_as_default` — query `setAsDefault` · `body` — JSON body
- **Returns (parsed)**: `CreatePolicyVersionResponse`
- **Returns (raw)**: `ApiResult[CreatePolicyVersionResponse, CreatePolicyVersion2ErrorBody]`
- **Error**: `CreatePolicyVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `VersionsLimitExceededException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PoliciesVersionRequest` | `amazon_iot_core/models/policies_version_request.py` |
| `PoliciesVersionRequestDict` | `amazon_iot_core/models/policies_version_request.py` |
| `CreatePolicyVersionResponse` | `amazon_iot_core/models/create_policy_version_response.py` |
| `CreatePolicyVersion2ErrorBody` | `amazon_iot_core/errors/create_policy_version2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `VersionsLimitExceededException` | `amazon_iot_core/models/versions_limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.versions.create_provisioning_template_version2

- **Route**: `POST /provisioning-templates/{templateName}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_provisioning_template_version2(template_name: str, *, set_as_default: bool | None = None, body: ProvisioningTemplatesVersionsRequest | ProvisioningTemplatesVersionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `set_as_default` — query `setAsDefault` · `body` — JSON body
- **Returns (parsed)**: `CreateProvisioningTemplateVersionResponse`
- **Returns (raw)**: `ApiResult[CreateProvisioningTemplateVersionResponse, CreateProvisioningTemplateVersion2ErrorBody]`
- **Error**: `CreateProvisioningTemplateVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ConflictingResourceUpdateException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProvisioningTemplatesVersionsRequest` | `amazon_iot_core/models/provisioning_templates_versions_request.py` |
| `ProvisioningTemplatesVersionsRequestDict` | `amazon_iot_core/models/provisioning_templates_versions_request.py` |
| `CreateProvisioningTemplateVersionResponse` | `amazon_iot_core/models/create_provisioning_template_version_response.py` |
| `CreateProvisioningTemplateVersion2ErrorBody` | `amazon_iot_core/errors/create_provisioning_template_version2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.versions.delete_package_version

- **Route**: `DELETE /packages/{packageName}/versions/{versionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_package_version(package_name: str, version_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`, `version_name`
- **Params**: `package_name` — path `packageName` · `version_name` — path `versionName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeletePackageVersionErrorBody]`
- **Error**: `DeletePackageVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePackageVersionErrorBody` | `amazon_iot_core/errors/delete_package_version_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.versions.delete_policy_version2

- **Route**: `DELETE /policies/{policyName}/version/{policyVersionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_policy_version2(policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `policy_version_id`
- **Params**: `policy_name` — path `policyName` · `policy_version_id` — path `policyVersionId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeletePolicyVersion2ErrorBody]`
- **Error**: `DeletePolicyVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `DeleteConflictException` [409] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePolicyVersion2ErrorBody` | `amazon_iot_core/errors/delete_policy_version2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `DeleteConflictException` | `amazon_iot_core/models/delete_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.versions.delete_provisioning_template_version2

- **Route**: `DELETE /provisioning-templates/{templateName}/versions/{versionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_provisioning_template_version2(template_name: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`, `version_id`
- **Params**: `template_name` — path `templateName` · `version_id` — path `versionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteProvisioningTemplateVersion2ErrorBody]`
- **Error**: `DeleteProvisioningTemplateVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `ConflictingResourceUpdateException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteProvisioningTemplateVersion2ErrorBody` | `amazon_iot_core/errors/delete_provisioning_template_version2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.versions.describe_provisioning_template_version2

- **Route**: `GET /provisioning-templates/{templateName}/versions/{versionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_provisioning_template_version2(template_name: str, version_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`, `version_id`
- **Params**: `template_name` — path `templateName` · `version_id` — path `versionId`
- **Returns (parsed)**: `DescribeProvisioningTemplateVersionResponse`
- **Returns (raw)**: `ApiResult[DescribeProvisioningTemplateVersionResponse, DescribeProvisioningTemplateVersion2ErrorBody]`
- **Error**: `DescribeProvisioningTemplateVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeProvisioningTemplateVersionResponse` | `amazon_iot_core/models/describe_provisioning_template_version_response.py` |
| `DescribeProvisioningTemplateVersion2ErrorBody` | `amazon_iot_core/errors/describe_provisioning_template_version2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.versions.get_package_version

- **Route**: `GET /packages/{packageName}/versions/{versionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_package_version(package_name: str, version_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`, `version_name`
- **Params**: `package_name` — path `packageName` · `version_name` — path `versionName`
- **Returns (parsed)**: `GetPackageVersionResponse`
- **Returns (raw)**: `ApiResult[GetPackageVersionResponse, GetPackageVersionErrorBody]`
- **Error**: `GetPackageVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPackageVersionResponse` | `amazon_iot_core/models/get_package_version_response.py` |
| `GetPackageVersionErrorBody` | `amazon_iot_core/errors/get_package_version_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.versions.get_policy_version2

- **Route**: `GET /policies/{policyName}/version/{policyVersionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_policy_version2(policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `policy_version_id`
- **Params**: `policy_name` — path `policyName` · `policy_version_id` — path `policyVersionId`
- **Returns (parsed)**: `GetPolicyVersionResponse`
- **Returns (raw)**: `ApiResult[GetPolicyVersionResponse, GetPolicyVersion2ErrorBody]`
- **Error**: `GetPolicyVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetPolicyVersionResponse` | `amazon_iot_core/models/get_policy_version_response.py` |
| `GetPolicyVersion2ErrorBody` | `amazon_iot_core/errors/get_policy_version2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.versions.list_package_versions

- **Route**: `GET /packages/{packageName}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_package_versions(package_name: str, *, status: StatusListPackageVersionsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`
- **Params**: `package_name` — path `packageName` · `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListPackageVersionsResponse`
- **Returns (raw)**: `ApiResult[ListPackageVersionsResponse, ListPackageVersionsErrorBody]`
- **Error**: `ListPackageVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListPackageVersionsOrStr` | `amazon_iot_core/models/enums/status_list_package_versions.py` |
| `ListPackageVersionsResponse` | `amazon_iot_core/models/list_package_versions_response.py` |
| `ListPackageVersionsErrorBody` | `amazon_iot_core/errors/list_package_versions_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.versions.list_policy_versions2

- **Route**: `GET /policies/{policyName}/version`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_policy_versions2(policy_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`
- **Params**: `policy_name` — path `policyName`
- **Returns (parsed)**: `ListPolicyVersionsResponse`
- **Returns (raw)**: `ApiResult[ListPolicyVersionsResponse, ListPolicyVersions2ErrorBody]`
- **Error**: `ListPolicyVersions2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPolicyVersionsResponse` | `amazon_iot_core/models/list_policy_versions_response.py` |
| `ListPolicyVersions2ErrorBody` | `amazon_iot_core/errors/list_policy_versions2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.versions.list_provisioning_template_versions2

- **Route**: `GET /provisioning-templates/{templateName}/versions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_provisioning_template_versions2(template_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `template_name`
- **Params**: `template_name` — path `templateName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListProvisioningTemplateVersionsResponse`
- **Returns (raw)**: `ApiResult[ListProvisioningTemplateVersionsResponse, ListProvisioningTemplateVersions2ErrorBody]`
- **Error**: `ListProvisioningTemplateVersions2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProvisioningTemplateVersionsResponse` | `amazon_iot_core/models/list_provisioning_template_versions_response.py` |
| `ListProvisioningTemplateVersions2ErrorBody` | `amazon_iot_core/errors/list_provisioning_template_versions2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.versions.set_default_policy_version2

- **Route**: `PATCH /policies/{policyName}/version/{policyVersionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_default_policy_version2(policy_name: str, policy_version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `policy_name`, `policy_version_id`
- **Params**: `policy_name` — path `policyName` · `policy_version_id` — path `policyVersionId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, SetDefaultPolicyVersion2ErrorBody]`
- **Error**: `SetDefaultPolicyVersion2ErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SetDefaultPolicyVersion2ErrorBody` | `amazon_iot_core/errors/set_default_policy_version2_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.versions.update_package_version

- **Route**: `PATCH /packages/{packageName}/versions/{versionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_package_version(package_name: str, version_name: str, *, client_token: str | None = None, body: PackagesVersionsRequestUpdatePackageVersion | PackagesVersionsRequestUpdatePackageVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `package_name`, `version_name`
- **Params**: `package_name` — path `packageName` · `version_name` — path `versionName` · `client_token` — query `clientToken` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdatePackageVersionErrorBody]`
- **Error**: `UpdatePackageVersionErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PackagesVersionsRequestUpdatePackageVersion` | `amazon_iot_core/models/packages_versions_request_update_package_version.py` |
| `PackagesVersionsRequestUpdatePackageVersionDict` | `amazon_iot_core/models/packages_versions_request_update_package_version.py` |
| `UpdatePackageVersionErrorBody` | `amazon_iot_core/errors/update_package_version_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

