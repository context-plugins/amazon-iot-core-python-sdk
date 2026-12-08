<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityProfiles — operations

Accessor: `client.security_profiles` · Source: `amazon_iot_core/apis/security_profiles.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_profiles.attach_security_profile

- **Route**: `PUT /security-profiles/{securityProfileName}/targets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_security_profile(security_profile_name: str, security_profile_target_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`, `security_profile_target_arn`
- **Params**: `security_profile_name` — path `securityProfileName` · `security_profile_target_arn` — query `securityProfileTargetArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AttachSecurityProfileErrorBody]`
- **Error**: `AttachSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `VersionConflictException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttachSecurityProfileErrorBody` | `amazon_iot_core/errors/attach_security_profile_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.security_profiles.create_security_profile

- **Route**: `POST /security-profiles/{securityProfileName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_security_profile(security_profile_name: str, *, body: SecurityProfilesRequest | SecurityProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`
- **Params**: `security_profile_name` — path `securityProfileName` · `body` — JSON body
- **Returns (parsed)**: `CreateSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[CreateSecurityProfileResponse, CreateSecurityProfileErrorBody]`
- **Error**: `CreateSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceAlreadyExistsException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SecurityProfilesRequest` | `amazon_iot_core/models/security_profiles_request.py` |
| `SecurityProfilesRequestDict` | `amazon_iot_core/models/security_profiles_request.py` |
| `CreateSecurityProfileResponse` | `amazon_iot_core/models/create_security_profile_response.py` |
| `CreateSecurityProfileErrorBody` | `amazon_iot_core/errors/create_security_profile_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.security_profiles.delete_security_profile

- **Route**: `DELETE /security-profiles/{securityProfileName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_security_profile(security_profile_name: str, *, expected_version: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`
- **Params**: `security_profile_name` — path `securityProfileName` · `expected_version` — query `expectedVersion`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSecurityProfileErrorBody]`
- **Error**: `DeleteSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `VersionConflictException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSecurityProfileErrorBody` | `amazon_iot_core/errors/delete_security_profile_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.security_profiles.describe_security_profile

- **Route**: `GET /security-profiles/{securityProfileName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_security_profile(security_profile_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`
- **Params**: `security_profile_name` — path `securityProfileName`
- **Returns (parsed)**: `DescribeSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[DescribeSecurityProfileResponse, DescribeSecurityProfileErrorBody]`
- **Error**: `DescribeSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeSecurityProfileResponse` | `amazon_iot_core/models/describe_security_profile_response.py` |
| `DescribeSecurityProfileErrorBody` | `amazon_iot_core/errors/describe_security_profile_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.security_profiles.detach_security_profile

- **Route**: `DELETE /security-profiles/{securityProfileName}/targets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_security_profile(security_profile_name: str, security_profile_target_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`, `security_profile_target_arn`
- **Params**: `security_profile_name` — path `securityProfileName` · `security_profile_target_arn` — query `securityProfileTargetArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DetachSecurityProfileErrorBody]`
- **Error**: `DetachSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DetachSecurityProfileErrorBody` | `amazon_iot_core/errors/detach_security_profile_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.security_profiles.list_security_profiles

- **Route**: `GET /security-profiles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_profiles(*, next_token: str | None = None, max_results: int | None = None, dimension_name: str | None = None, metric_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `dimension_name` — query `dimensionName` · `metric_name` — query `metricName`
- **Returns (parsed)**: `ListSecurityProfilesResponse`
- **Returns (raw)**: `ApiResult[ListSecurityProfilesResponse, ListSecurityProfilesErrorBody]`
- **Error**: `ListSecurityProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityProfilesResponse` | `amazon_iot_core/models/list_security_profiles_response.py` |
| `ListSecurityProfilesErrorBody` | `amazon_iot_core/errors/list_security_profiles_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.security_profiles.list_targets_for_security_profile

- **Route**: `GET /security-profiles/{securityProfileName}/targets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_targets_for_security_profile(security_profile_name: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`
- **Params**: `security_profile_name` — path `securityProfileName` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListTargetsForSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[ListTargetsForSecurityProfileResponse, ListTargetsForSecurityProfileErrorBody]`
- **Error**: `ListTargetsForSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTargetsForSecurityProfileResponse` | `amazon_iot_core/models/list_targets_for_security_profile_response.py` |
| `ListTargetsForSecurityProfileErrorBody` | `amazon_iot_core/errors/list_targets_for_security_profile_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.security_profiles.update_security_profile

- **Route**: `PATCH /security-profiles/{securityProfileName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_security_profile(security_profile_name: str, *, expected_version: int | None = None, body: SecurityProfilesRequestUpdateSecurityProfile | SecurityProfilesRequestUpdateSecurityProfileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_name`
- **Params**: `security_profile_name` — path `securityProfileName` · `expected_version` — query `expectedVersion` · `body` — JSON body
- **Returns (parsed)**: `UpdateSecurityProfileResponse`
- **Returns (raw)**: `ApiResult[UpdateSecurityProfileResponse, UpdateSecurityProfileErrorBody]`
- **Error**: `UpdateSecurityProfileErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `VersionConflictException` [409] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SecurityProfilesRequestUpdateSecurityProfile` | `amazon_iot_core/models/security_profiles_request_update_security_profile.py` |
| `SecurityProfilesRequestUpdateSecurityProfileDict` | `amazon_iot_core/models/security_profiles_request_update_security_profile.py` |
| `UpdateSecurityProfileResponse` | `amazon_iot_core/models/update_security_profile_response.py` |
| `UpdateSecurityProfileErrorBody` | `amazon_iot_core/errors/update_security_profile_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `VersionConflictException` | `amazon_iot_core/models/version_conflict_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

