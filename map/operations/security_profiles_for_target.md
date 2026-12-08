<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityProfilesForTarget — operations

Accessor: `client.security_profiles_for_target` · Source: `amazon_iot_core/apis/security_profiles_for_target.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_profiles_for_target.list_security_profiles_for_target

- **Route**: `GET /security-profiles-for-target`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_security_profiles_for_target(security_profile_target_arn: str, *, next_token: str | None = None, max_results: int | None = None, recursive: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `security_profile_target_arn`
- **Params**: `security_profile_target_arn` — query `securityProfileTargetArn` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `recursive` — query
- **Returns (parsed)**: `ListSecurityProfilesForTargetResponse`
- **Returns (raw)**: `ApiResult[ListSecurityProfilesForTargetResponse, ListSecurityProfilesForTargetErrorBody]`
- **Error**: `ListSecurityProfilesForTargetErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSecurityProfilesForTargetResponse` | `amazon_iot_core/models/list_security_profiles_for_target_response.py` |
| `ListSecurityProfilesForTargetErrorBody` | `amazon_iot_core/errors/list_security_profiles_for_target_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

