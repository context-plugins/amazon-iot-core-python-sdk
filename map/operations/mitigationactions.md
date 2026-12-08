<!-- Generated file — do not edit; regenerated with the SDK. -->

# Mitigationactions — operations

Accessor: `client.mitigationactions` · Source: `amazon_iot_core/apis/mitigationactions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mitigationactions.create_mitigation_action

- **Route**: `POST /mitigationactions/actions/{actionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_mitigation_action(action_name: str, *, body: MitigationactionsActionsRequest | MitigationactionsActionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `action_name`
- **Params**: `action_name` — path `actionName` · `body` — JSON body
- **Returns (parsed)**: `CreateMitigationActionResponse`
- **Returns (raw)**: `ApiResult[CreateMitigationActionResponse, CreateMitigationActionErrorBody]`
- **Error**: `CreateMitigationActionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MitigationactionsActionsRequest` | `amazon_iot_core/models/mitigationactions_actions_request.py` |
| `MitigationactionsActionsRequestDict` | `amazon_iot_core/models/mitigationactions_actions_request.py` |
| `CreateMitigationActionResponse` | `amazon_iot_core/models/create_mitigation_action_response.py` |
| `CreateMitigationActionErrorBody` | `amazon_iot_core/errors/create_mitigation_action_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.mitigationactions.delete_mitigation_action

- **Route**: `DELETE /mitigationactions/actions/{actionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_mitigation_action(action_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `action_name`
- **Params**: `action_name` — path `actionName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteMitigationActionErrorBody]`
- **Error**: `DeleteMitigationActionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteMitigationActionErrorBody` | `amazon_iot_core/errors/delete_mitigation_action_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.mitigationactions.describe_mitigation_action

- **Route**: `GET /mitigationactions/actions/{actionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_mitigation_action(action_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `action_name`
- **Params**: `action_name` — path `actionName`
- **Returns (parsed)**: `DescribeMitigationActionResponse`
- **Returns (raw)**: `ApiResult[DescribeMitigationActionResponse, DescribeMitigationActionErrorBody]`
- **Error**: `DescribeMitigationActionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeMitigationActionResponse` | `amazon_iot_core/models/describe_mitigation_action_response.py` |
| `DescribeMitigationActionErrorBody` | `amazon_iot_core/errors/describe_mitigation_action_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.mitigationactions.list_mitigation_actions

- **Route**: `GET /mitigationactions/actions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_mitigation_actions(*, action_type: ActionTypeListMitigationActionsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `action_type` — query `actionType` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListMitigationActionsResponse`
- **Returns (raw)**: `ApiResult[ListMitigationActionsResponse, ListMitigationActionsErrorBody]`
- **Error**: `ListMitigationActionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTypeListMitigationActionsOrStr` | `amazon_iot_core/models/enums/action_type_list_mitigation_actions.py` |
| `ListMitigationActionsResponse` | `amazon_iot_core/models/list_mitigation_actions_response.py` |
| `ListMitigationActionsErrorBody` | `amazon_iot_core/errors/list_mitigation_actions_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.mitigationactions.update_mitigation_action

- **Route**: `PATCH /mitigationactions/actions/{actionName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_mitigation_action(action_name: str, *, body: MitigationactionsActionsRequestUpdateMitigationAction | MitigationactionsActionsRequestUpdateMitigationActionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `action_name`
- **Params**: `action_name` — path `actionName` · `body` — JSON body
- **Returns (parsed)**: `UpdateMitigationActionResponse`
- **Returns (raw)**: `ApiResult[UpdateMitigationActionResponse, UpdateMitigationActionErrorBody]`
- **Error**: `UpdateMitigationActionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MitigationactionsActionsRequestUpdateMitigationAction` | `amazon_iot_core/models/mitigationactions_actions_request_update_mitigation_action.py` |
| `MitigationactionsActionsRequestUpdateMitigationActionDict` | `amazon_iot_core/models/mitigationactions_actions_request_update_mitigation_action.py` |
| `UpdateMitigationActionResponse` | `amazon_iot_core/models/update_mitigation_action_response.py` |
| `UpdateMitigationActionErrorBody` | `amazon_iot_core/errors/update_mitigation_action_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

