<!-- Generated file — do not edit; regenerated with the SDK. -->

# Rules — operations

Accessor: `client.rules` · Source: `amazon_iot_core/apis/rules.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rules.create_topic_rule

- **Route**: `POST /rules/{ruleName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_topic_rule(rule_name: str, *, x_amz_tagging: str | None = None, body: TopicRulePayload | TopicRulePayloadDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName` · `x_amz_tagging` — header `x-amz-tagging` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CreateTopicRuleErrorBody]`
- **Error**: `CreateTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TopicRulePayload` | `amazon_iot_core/models/topic_rule_payload.py` |
| `TopicRulePayloadDict` | `amazon_iot_core/models/topic_rule_payload.py` |
| `CreateTopicRuleErrorBody` | `amazon_iot_core/errors/create_topic_rule_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.rules.delete_topic_rule

- **Route**: `DELETE /rules/{ruleName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_topic_rule(rule_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteTopicRuleErrorBody]`
- **Error**: `DeleteTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteTopicRuleErrorBody` | `amazon_iot_core/errors/delete_topic_rule_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.rules.disable_topic_rule

- **Route**: `POST /rules/{ruleName}/disable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_topic_rule(rule_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DisableTopicRuleErrorBody]`
- **Error**: `DisableTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisableTopicRuleErrorBody` | `amazon_iot_core/errors/disable_topic_rule_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.rules.enable_topic_rule

- **Route**: `POST /rules/{ruleName}/enable`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_topic_rule(rule_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, EnableTopicRuleErrorBody]`
- **Error**: `EnableTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EnableTopicRuleErrorBody` | `amazon_iot_core/errors/enable_topic_rule_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.rules.get_topic_rule

- **Route**: `GET /rules/{ruleName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_topic_rule(rule_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName`
- **Returns (parsed)**: `GetTopicRuleResponse`
- **Returns (raw)**: `ApiResult[GetTopicRuleResponse, GetTopicRuleErrorBody]`
- **Error**: `GetTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetTopicRuleResponse` | `amazon_iot_core/models/get_topic_rule_response.py` |
| `GetTopicRuleErrorBody` | `amazon_iot_core/errors/get_topic_rule_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.rules.list_topic_rules

- **Route**: `GET /rules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_topic_rules(*, topic: str | None = None, max_results: int | None = None, next_token: str | None = None, rule_disabled: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `topic` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `rule_disabled` — query `ruleDisabled`
- **Returns (parsed)**: `ListTopicRulesResponse`
- **Returns (raw)**: `ApiResult[ListTopicRulesResponse, ListTopicRulesErrorBody]`
- **Error**: `ListTopicRulesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTopicRulesResponse` | `amazon_iot_core/models/list_topic_rules_response.py` |
| `ListTopicRulesErrorBody` | `amazon_iot_core/errors/list_topic_rules_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

### client.rules.replace_topic_rule

- **Route**: `PATCH /rules/{ruleName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def replace_topic_rule(rule_name: str, *, body: TopicRulePayload | TopicRulePayloadDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rule_name`
- **Params**: `rule_name` — path `ruleName` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, ReplaceTopicRuleErrorBody]`
- **Error**: `ReplaceTopicRuleErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ConflictingResourceUpdateException` [409] · `InternalException` [500] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TopicRulePayload` | `amazon_iot_core/models/topic_rule_payload.py` |
| `TopicRulePayloadDict` | `amazon_iot_core/models/topic_rule_payload.py` |
| `ReplaceTopicRuleErrorBody` | `amazon_iot_core/errors/replace_topic_rule_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iot_core/models/unauthorized_exception.py` |
| `ConflictingResourceUpdateException` | `amazon_iot_core/models/conflicting_resource_update_exception.py` |
| `InternalException` | `amazon_iot_core/models/internal_exception.py` |
| `ServiceUnavailableException` | `amazon_iot_core/models/service_unavailable_exception.py` |

