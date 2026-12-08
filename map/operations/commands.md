<!-- Generated file — do not edit; regenerated with the SDK. -->

# Commands — operations

Accessor: `client.commands` · Source: `amazon_iot_core/apis/commands.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.commands.create_command

- **Route**: `PUT /commands/{commandId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_command(command_id: str, *, body: CommandsRequest | CommandsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `command_id`
- **Params**: `command_id` — path `commandId` · `body` — JSON body
- **Returns (parsed)**: `CreateCommandResponse`
- **Returns (raw)**: `ApiResult[CreateCommandResponse, CreateCommandErrorBody]`
- **Error**: `CreateCommandErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CommandsRequest` | `amazon_iot_core/models/commands_request.py` |
| `CommandsRequestDict` | `amazon_iot_core/models/commands_request.py` |
| `CreateCommandResponse` | `amazon_iot_core/models/create_command_response.py` |
| `CreateCommandErrorBody` | `amazon_iot_core/errors/create_command_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iot_core/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.commands.delete_command

- **Route**: `DELETE /commands/{commandId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_command(command_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `command_id`
- **Params**: `command_id` — path `commandId`
- **Returns (parsed)**: `DeleteCommandResponse`
- **Returns (raw)**: `ApiResult[DeleteCommandResponse, DeleteCommandErrorBody]`
- **Error**: `DeleteCommandErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCommandResponse` | `amazon_iot_core/models/delete_command_response.py` |
| `DeleteCommandErrorBody` | `amazon_iot_core/errors/delete_command_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.commands.get_command

- **Route**: `GET /commands/{commandId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_command(command_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `command_id`
- **Params**: `command_id` — path `commandId`
- **Returns (parsed)**: `GetCommandResponse`
- **Returns (raw)**: `ApiResult[GetCommandResponse, GetCommandErrorBody]`
- **Error**: `GetCommandErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCommandResponse` | `amazon_iot_core/models/get_command_response.py` |
| `GetCommandErrorBody` | `amazon_iot_core/errors/get_command_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.commands.list_commands

- **Route**: `GET /commands`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_commands(*, max_results: int | None = None, next_token: str | None = None, namespace: NamespaceListCommandsOrStr | None = None, command_parameter_name: str | None = None, sort_order: SortOrderAwsIoTCommandsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken` · `namespace` — query · `command_parameter_name` — query `commandParameterName` · `sort_order` — query `sortOrder`
- **Returns (parsed)**: `ListCommandsResponse`
- **Returns (raw)**: `ApiResult[ListCommandsResponse, ListCommandsErrorBody]`
- **Error**: `ListCommandsErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NamespaceListCommandsOrStr` | `amazon_iot_core/models/enums/namespace_list_commands.py` |
| `SortOrderAwsIoTCommandsApiOrStr` | `amazon_iot_core/models/enums/sort_order_aws_io_t_commands_api.py` |
| `ListCommandsResponse` | `amazon_iot_core/models/list_commands_response.py` |
| `ListCommandsErrorBody` | `amazon_iot_core/errors/list_commands_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

### client.commands.update_command

- **Route**: `PATCH /commands/{commandId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_command(command_id: str, *, body: CommandsRequestUpdateCommand | CommandsRequestUpdateCommandDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `command_id`
- **Params**: `command_id` — path `commandId` · `body` — JSON body
- **Returns (parsed)**: `UpdateCommandResponse`
- **Returns (raw)**: `ApiResult[UpdateCommandResponse, UpdateCommandErrorBody]`
- **Error**: `UpdateCommandErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CommandsRequestUpdateCommand` | `amazon_iot_core/models/commands_request_update_command.py` |
| `CommandsRequestUpdateCommandDict` | `amazon_iot_core/models/commands_request_update_command.py` |
| `UpdateCommandResponse` | `amazon_iot_core/models/update_command_response.py` |
| `UpdateCommandErrorBody` | `amazon_iot_core/errors/update_command_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_core/models/conflict_exception.py` |
| `InternalServerException` | `amazon_iot_core/models/internal_server_exception.py` |

