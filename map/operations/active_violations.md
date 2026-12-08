<!-- Generated file — do not edit; regenerated with the SDK. -->

# ActiveViolations — operations

Accessor: `client.active_violations` · Source: `amazon_iot_core/apis/active_violations.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.active_violations.list_active_violations

- **Route**: `GET /active-violations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_active_violations(*, thing_name: str | None = None, security_profile_name: str | None = None, behavior_criteria_type: BehaviorCriteriaTypeOrStr | None = None, list_suppressed_alerts: bool | None = None, verification_state: VerificationStateListActiveViolationsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `thing_name` — query `thingName` · `security_profile_name` — query `securityProfileName` · `behavior_criteria_type` — query `behaviorCriteriaType` · `list_suppressed_alerts` — query `listSuppressedAlerts` · `verification_state` — query `verificationState` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListActiveViolationsResponse`
- **Returns (raw)**: `ApiResult[ListActiveViolationsResponse, ListActiveViolationsErrorBody]`
- **Error**: `ListActiveViolationsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BehaviorCriteriaTypeOrStr` | `amazon_iot_core/models/enums/behavior_criteria_type.py` |
| `VerificationStateListActiveViolationsOrStr` | `amazon_iot_core/models/enums/verification_state_list_active_violations.py` |
| `ListActiveViolationsResponse` | `amazon_iot_core/models/list_active_violations_response.py` |
| `ListActiveViolationsErrorBody` | `amazon_iot_core/errors/list_active_violations_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

