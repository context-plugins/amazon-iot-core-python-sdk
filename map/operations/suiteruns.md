<!-- Generated file — do not edit; regenerated with the SDK. -->

# Suiteruns — operations

Accessor: `client.suiteruns` · Source: `amazon_iot_core/apis/suiteruns.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.suiteruns.get_suite_run

- **Route**: `GET /suiteDefinitions/{suiteDefinitionId}/suiteRuns/{suiteRunId}`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def get_suite_run(suite_definition_id: str, suite_run_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `suite_definition_id`, `suite_run_id`
- **Params**: `suite_definition_id` — path `suiteDefinitionId` · `suite_run_id` — path `suiteRunId`
- **Returns (parsed)**: `GetSuiteRunResponse`
- **Returns (raw)**: `ApiResult[GetSuiteRunResponse, GetSuiteRunErrorBody]`
- **Error**: `GetSuiteRunErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorResourceNotFoundException` [404] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSuiteRunResponse` | `amazon_iot_core/models/get_suite_run_response.py` |
| `GetSuiteRunErrorBody` | `amazon_iot_core/errors/get_suite_run_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorResourceNotFoundException` | `amazon_iot_core/models/api_iotdeviceadvisor_resource_not_found_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.suiteruns.list_suite_runs

- **Route**: `GET /suiteRuns`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def list_suite_runs(*, suite_definition_id: str | None = None, suite_definition_version: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `suite_definition_id` — query `suiteDefinitionId` · `suite_definition_version` — query `suiteDefinitionVersion` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSuiteRunsResponse`
- **Returns (raw)**: `ApiResult[ListSuiteRunsResponse, ListSuiteRunsErrorBody]`
- **Error**: `ListSuiteRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSuiteRunsResponse` | `amazon_iot_core/models/list_suite_runs_response.py` |
| `ListSuiteRunsErrorBody` | `amazon_iot_core/errors/list_suite_runs_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.suiteruns.start_suite_run

- **Route**: `POST /suiteDefinitions/{suiteDefinitionId}/suiteRuns`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def start_suite_run(suite_definition_id: str, *, body: SuiteDefinitionsSuiteRunsRequest | SuiteDefinitionsSuiteRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `suite_definition_id`
- **Params**: `suite_definition_id` — path `suiteDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `StartSuiteRunResponse`
- **Returns (raw)**: `ApiResult[StartSuiteRunResponse, StartSuiteRunErrorBody]`
- **Error**: `StartSuiteRunErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorConflictException` [400] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuiteDefinitionsSuiteRunsRequest` | `amazon_iot_core/models/suite_definitions_suite_runs_request.py` |
| `SuiteDefinitionsSuiteRunsRequestDict` | `amazon_iot_core/models/suite_definitions_suite_runs_request.py` |
| `StartSuiteRunResponse` | `amazon_iot_core/models/start_suite_run_response.py` |
| `StartSuiteRunErrorBody` | `amazon_iot_core/errors/start_suite_run_error.py` |
| `ApiIotdeviceadvisorConflictException` | `amazon_iot_core/models/api_iotdeviceadvisor_conflict_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

