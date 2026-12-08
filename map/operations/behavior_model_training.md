<!-- Generated file — do not edit; regenerated with the SDK. -->

# BehaviorModelTraining — operations

Accessor: `client.behavior_model_training` · Source: `amazon_iot_core/apis/behavior_model_training.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.behavior_model_training.get_behavior_model_training_summaries

- **Route**: `GET /behavior-model-training/summaries`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_behavior_model_training_summaries(*, security_profile_name: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `security_profile_name` — query `securityProfileName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `GetBehaviorModelTrainingSummariesResponse`
- **Returns (raw)**: `ApiResult[GetBehaviorModelTrainingSummariesResponse, GetBehaviorModelTrainingSummariesErrorBody]`
- **Error**: `GetBehaviorModelTrainingSummariesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBehaviorModelTrainingSummariesResponse` | `amazon_iot_core/models/get_behavior_model_training_summaries_response.py` |
| `GetBehaviorModelTrainingSummariesErrorBody` | `amazon_iot_core/errors/get_behavior_model_training_summaries_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

