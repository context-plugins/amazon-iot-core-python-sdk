<!-- Generated file — do not edit; regenerated with the SDK. -->

# Violations — operations

Accessor: `client.violations` · Source: `amazon_iot_core/apis/violations.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.violations.put_verification_state_on_violation

- **Route**: `POST /violations/verification-state/{violationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_verification_state_on_violation(violation_id: str, *, body: ViolationsVerificationStateRequest | ViolationsVerificationStateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `violation_id`
- **Params**: `violation_id` — path `violationId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PutVerificationStateOnViolationErrorBody]`
- **Error**: `PutVerificationStateOnViolationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViolationsVerificationStateRequest` | `amazon_iot_core/models/violations_verification_state_request.py` |
| `ViolationsVerificationStateRequestDict` | `amazon_iot_core/models/violations_verification_state_request.py` |
| `PutVerificationStateOnViolationErrorBody` | `amazon_iot_core/errors/put_verification_state_on_violation_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

