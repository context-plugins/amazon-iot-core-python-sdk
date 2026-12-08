<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecurityProfileBehaviors — operations

Accessor: `client.security_profile_behaviors` · Source: `amazon_iot_core/apis/security_profile_behaviors.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.security_profile_behaviors.validate_security_profile_behaviors

- **Route**: `POST /security-profile-behaviors/validate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def validate_security_profile_behaviors(*, body: SecurityProfileBehaviorsValidateRequest | SecurityProfileBehaviorsValidateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ValidateSecurityProfileBehaviorsResponse`
- **Returns (raw)**: `ApiResult[ValidateSecurityProfileBehaviorsResponse, ValidateSecurityProfileBehaviorsErrorBody]`
- **Error**: `ValidateSecurityProfileBehaviorsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SecurityProfileBehaviorsValidateRequest` | `amazon_iot_core/models/security_profile_behaviors_validate_request.py` |
| `SecurityProfileBehaviorsValidateRequestDict` | `amazon_iot_core/models/security_profile_behaviors_validate_request.py` |
| `ValidateSecurityProfileBehaviorsResponse` | `amazon_iot_core/models/validate_security_profile_behaviors_response.py` |
| `ValidateSecurityProfileBehaviorsErrorBody` | `amazon_iot_core/errors/validate_security_profile_behaviors_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

