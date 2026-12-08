<!-- Generated file — do not edit; regenerated with the SDK. -->

# Confirmdestination — operations

Accessor: `client.confirmdestination` · Source: `amazon_iot_core/apis/confirmdestination.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.confirmdestination.confirm_topic_rule_destination

- **Route**: `GET /confirmdestination/{confirmationToken+}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def confirm_topic_rule_destination(confirmation_token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `confirmation_token`
- **Params**: `confirmation_token` — path `confirmationToken`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ConfirmTopicRuleDestinationErrorBody]`
- **Error**: `ConfirmTopicRuleDestinationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConfirmTopicRuleDestinationErrorBody` | `amazon_iot_core/errors/confirm_topic_rule_destination_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

