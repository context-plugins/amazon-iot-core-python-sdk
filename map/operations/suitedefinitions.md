<!-- Generated file — do not edit; regenerated with the SDK. -->

# Suitedefinitions — operations

Accessor: `client.suitedefinitions` · Source: `amazon_iot_core/apis/suitedefinitions.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.suitedefinitions.create_suite_definition

- **Route**: `POST /suiteDefinitions`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def create_suite_definition(*, body: SuiteDefinitionsRequest | SuiteDefinitionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateSuiteDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateSuiteDefinitionResponse, CreateSuiteDefinitionErrorBody]`
- **Error**: `CreateSuiteDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuiteDefinitionsRequest` | `amazon_iot_core/models/suite_definitions_request.py` |
| `SuiteDefinitionsRequestDict` | `amazon_iot_core/models/suite_definitions_request.py` |
| `CreateSuiteDefinitionResponse` | `amazon_iot_core/models/create_suite_definition_response.py` |
| `CreateSuiteDefinitionErrorBody` | `amazon_iot_core/errors/create_suite_definition_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.suitedefinitions.delete_suite_definition

- **Route**: `DELETE /suiteDefinitions/{suiteDefinitionId}`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def delete_suite_definition(suite_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `suite_definition_id`
- **Params**: `suite_definition_id` — path `suiteDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSuiteDefinitionErrorBody]`
- **Error**: `DeleteSuiteDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSuiteDefinitionErrorBody` | `amazon_iot_core/errors/delete_suite_definition_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.suitedefinitions.get_suite_definition

- **Route**: `GET /suiteDefinitions/{suiteDefinitionId}`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def get_suite_definition(suite_definition_id: str, *, suite_definition_version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `suite_definition_id`
- **Params**: `suite_definition_id` — path `suiteDefinitionId` · `suite_definition_version` — query `suiteDefinitionVersion`
- **Returns (parsed)**: `GetSuiteDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetSuiteDefinitionResponse, GetSuiteDefinitionErrorBody]`
- **Error**: `GetSuiteDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorResourceNotFoundException` [404] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSuiteDefinitionResponse` | `amazon_iot_core/models/get_suite_definition_response.py` |
| `GetSuiteDefinitionErrorBody` | `amazon_iot_core/errors/get_suite_definition_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorResourceNotFoundException` | `amazon_iot_core/models/api_iotdeviceadvisor_resource_not_found_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.suitedefinitions.list_suite_definitions

- **Route**: `GET /suiteDefinitions`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def list_suite_definitions(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListSuiteDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListSuiteDefinitionsResponse, ListSuiteDefinitionsErrorBody]`
- **Error**: `ListSuiteDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSuiteDefinitionsResponse` | `amazon_iot_core/models/list_suite_definitions_response.py` |
| `ListSuiteDefinitionsErrorBody` | `amazon_iot_core/errors/list_suite_definitions_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

### client.suitedefinitions.update_suite_definition

- **Route**: `PATCH /suiteDefinitions/{suiteDefinitionId}`
- **Auth**: `sigv4`
- **Server**: `quinary`
- **Signature**: `def update_suite_definition(suite_definition_id: str, *, body: SuiteDefinitionsRequestUpdateSuiteDefinition | SuiteDefinitionsRequestUpdateSuiteDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `suite_definition_id`
- **Params**: `suite_definition_id` — path `suiteDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `UpdateSuiteDefinitionResponse`
- **Returns (raw)**: `ApiResult[UpdateSuiteDefinitionResponse, UpdateSuiteDefinitionErrorBody]`
- **Error**: `UpdateSuiteDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `ApiIotdeviceadvisorValidationException` [400] · `ApiIotdeviceadvisorInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SuiteDefinitionsRequestUpdateSuiteDefinition` | `amazon_iot_core/models/suite_definitions_request_update_suite_definition.py` |
| `SuiteDefinitionsRequestUpdateSuiteDefinitionDict` | `amazon_iot_core/models/suite_definitions_request_update_suite_definition.py` |
| `UpdateSuiteDefinitionResponse` | `amazon_iot_core/models/update_suite_definition_response.py` |
| `UpdateSuiteDefinitionErrorBody` | `amazon_iot_core/errors/update_suite_definition_error.py` |
| `ApiIotdeviceadvisorValidationException` | `amazon_iot_core/models/api_iotdeviceadvisor_validation_exception.py` |
| `ApiIotdeviceadvisorInternalServerException` | `amazon_iot_core/models/api_iotdeviceadvisor_internal_server_exception.py` |

