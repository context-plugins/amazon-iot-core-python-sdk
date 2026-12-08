<!-- Generated file — do not edit; regenerated with the SDK. -->

# CommandExecutions — operations

Accessor: `client.command_executions` · Source: `amazon_iot_core/apis/command_executions.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.command_executions.delete_command_execution

- **Route**: `DELETE /command-executions/{executionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_command_execution(execution_id: str, target_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `execution_id`, `target_arn`
- **Params**: `execution_id` — path `executionId` · `target_arn` — query `targetArn`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCommandExecutionErrorBody]`
- **Error**: `DeleteCommandExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCommandExecutionErrorBody` | `amazon_iot_core/errors/delete_command_execution_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.command_executions.get_command_execution

- **Route**: `GET /command-executions/{executionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_command_execution(execution_id: str, target_arn: str, *, include_result: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `execution_id`, `target_arn`
- **Params**: `execution_id` — path `executionId` · `target_arn` — query `targetArn` · `include_result` — query `includeResult`
- **Returns (parsed)**: `GetCommandExecutionResponse`
- **Returns (raw)**: `ApiResult[GetCommandExecutionResponse, GetCommandExecutionErrorBody]`
- **Error**: `GetCommandExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCommandExecutionResponse` | `amazon_iot_core/models/get_command_execution_response.py` |
| `GetCommandExecutionErrorBody` | `amazon_iot_core/errors/get_command_execution_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.command_executions.list_command_executions

- **Route**: `POST /command-executions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_command_executions(*, max_results: int | None = None, next_token: str | None = None, body: CommandExecutionsRequest | CommandExecutionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `ListCommandExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListCommandExecutionsResponse, ListCommandExecutionsErrorBody]`
- **Error**: `ListCommandExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CommandExecutionsRequest` | `amazon_iot_core/models/command_executions_request.py` |
| `CommandExecutionsRequestDict` | `amazon_iot_core/models/command_executions_request.py` |
| `ListCommandExecutionsResponse` | `amazon_iot_core/models/list_command_executions_response.py` |
| `ListCommandExecutionsErrorBody` | `amazon_iot_core/errors/list_command_executions_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

