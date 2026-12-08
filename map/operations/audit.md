<!-- Generated file — do not edit; regenerated with the SDK. -->

# Audit — operations

Accessor: `client.audit` · Source: `amazon_iot_core/apis/audit.py` · 25 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.audit.cancel_audit_mitigation_actions_task

- **Route**: `PUT /audit/mitigationactions/tasks/{taskId}/cancel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_audit_mitigation_actions_task(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelAuditMitigationActionsTaskErrorBody]`
- **Error**: `CancelAuditMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelAuditMitigationActionsTaskErrorBody` | `amazon_iot_core/errors/cancel_audit_mitigation_actions_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.cancel_audit_task

- **Route**: `PUT /audit/tasks/{taskId}/cancel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_audit_task(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CancelAuditTaskErrorBody]`
- **Error**: `CancelAuditTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelAuditTaskErrorBody` | `amazon_iot_core/errors/cancel_audit_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.create_audit_suppression

- **Route**: `POST /audit/suppressions/create`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_audit_suppression(*, body: AuditSuppressionsCreateRequest | AuditSuppressionsCreateRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateAuditSuppressionErrorBody]`
- **Error**: `CreateAuditSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppressionsCreateRequest` | `amazon_iot_core/models/audit_suppressions_create_request.py` |
| `AuditSuppressionsCreateRequestDict` | `amazon_iot_core/models/audit_suppressions_create_request.py` |
| `CreateAuditSuppressionErrorBody` | `amazon_iot_core/errors/create_audit_suppression_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.create_scheduled_audit

- **Route**: `POST /audit/scheduledaudits/{scheduledAuditName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_scheduled_audit(scheduled_audit_name: str, *, body: AuditScheduledauditsRequest | AuditScheduledauditsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scheduled_audit_name`
- **Params**: `scheduled_audit_name` — path `scheduledAuditName` · `body` — JSON body
- **Returns (parsed)**: `CreateScheduledAuditResponse`
- **Returns (raw)**: `ApiResult[CreateScheduledAuditResponse, CreateScheduledAuditErrorBody]`
- **Error**: `CreateScheduledAuditErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceAlreadyExistsException` [409] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditScheduledauditsRequest` | `amazon_iot_core/models/audit_scheduledaudits_request.py` |
| `AuditScheduledauditsRequestDict` | `amazon_iot_core/models/audit_scheduledaudits_request.py` |
| `CreateScheduledAuditResponse` | `amazon_iot_core/models/create_scheduled_audit_response.py` |
| `CreateScheduledAuditErrorBody` | `amazon_iot_core/errors/create_scheduled_audit_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceAlreadyExistsException` | `amazon_iot_core/models/resource_already_exists_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.delete_account_audit_configuration

- **Route**: `DELETE /audit/configuration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_account_audit_configuration(*, delete_scheduled_audits: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `delete_scheduled_audits` — query `deleteScheduledAudits`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAccountAuditConfigurationErrorBody]`
- **Error**: `DeleteAccountAuditConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccountAuditConfigurationErrorBody` | `amazon_iot_core/errors/delete_account_audit_configuration_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.delete_audit_suppression

- **Route**: `POST /audit/suppressions/delete`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_audit_suppression(*, body: AuditSuppressionsDeleteRequest | AuditSuppressionsDeleteRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAuditSuppressionErrorBody]`
- **Error**: `DeleteAuditSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppressionsDeleteRequest` | `amazon_iot_core/models/audit_suppressions_delete_request.py` |
| `AuditSuppressionsDeleteRequestDict` | `amazon_iot_core/models/audit_suppressions_delete_request.py` |
| `DeleteAuditSuppressionErrorBody` | `amazon_iot_core/errors/delete_audit_suppression_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.delete_scheduled_audit

- **Route**: `DELETE /audit/scheduledaudits/{scheduledAuditName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_scheduled_audit(scheduled_audit_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scheduled_audit_name`
- **Params**: `scheduled_audit_name` — path `scheduledAuditName`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteScheduledAuditErrorBody]`
- **Error**: `DeleteScheduledAuditErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteScheduledAuditErrorBody` | `amazon_iot_core/errors/delete_scheduled_audit_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.describe_account_audit_configuration

- **Route**: `GET /audit/configuration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_account_audit_configuration(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DescribeAccountAuditConfigurationResponse`
- **Returns (raw)**: `ApiResult[DescribeAccountAuditConfigurationResponse, DescribeAccountAuditConfigurationErrorBody]`
- **Error**: `DescribeAccountAuditConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `ThrottlingException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAccountAuditConfigurationResponse` | `amazon_iot_core/models/describe_account_audit_configuration_response.py` |
| `DescribeAccountAuditConfigurationErrorBody` | `amazon_iot_core/errors/describe_account_audit_configuration_error.py` |
| `ThrottlingException` | `amazon_iot_core/models/throttling_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.describe_audit_finding

- **Route**: `GET /audit/findings/{findingId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_audit_finding(finding_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `finding_id`
- **Params**: `finding_id` — path `findingId`
- **Returns (parsed)**: `DescribeAuditFindingResponse`
- **Returns (raw)**: `ApiResult[DescribeAuditFindingResponse, DescribeAuditFindingErrorBody]`
- **Error**: `DescribeAuditFindingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAuditFindingResponse` | `amazon_iot_core/models/describe_audit_finding_response.py` |
| `DescribeAuditFindingErrorBody` | `amazon_iot_core/errors/describe_audit_finding_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.describe_audit_mitigation_actions_task

- **Route**: `GET /audit/mitigationactions/tasks/{taskId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_audit_mitigation_actions_task(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `DescribeAuditMitigationActionsTaskResponse`
- **Returns (raw)**: `ApiResult[DescribeAuditMitigationActionsTaskResponse, DescribeAuditMitigationActionsTaskErrorBody]`
- **Error**: `DescribeAuditMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAuditMitigationActionsTaskResponse` | `amazon_iot_core/models/describe_audit_mitigation_actions_task_response.py` |
| `DescribeAuditMitigationActionsTaskErrorBody` | `amazon_iot_core/errors/describe_audit_mitigation_actions_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.describe_audit_suppression

- **Route**: `POST /audit/suppressions/describe`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_audit_suppression(*, body: AuditSuppressionsDescribeRequest | AuditSuppressionsDescribeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `DescribeAuditSuppressionResponse`
- **Returns (raw)**: `ApiResult[DescribeAuditSuppressionResponse, DescribeAuditSuppressionErrorBody]`
- **Error**: `DescribeAuditSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppressionsDescribeRequest` | `amazon_iot_core/models/audit_suppressions_describe_request.py` |
| `AuditSuppressionsDescribeRequestDict` | `amazon_iot_core/models/audit_suppressions_describe_request.py` |
| `DescribeAuditSuppressionResponse` | `amazon_iot_core/models/describe_audit_suppression_response.py` |
| `DescribeAuditSuppressionErrorBody` | `amazon_iot_core/errors/describe_audit_suppression_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.describe_audit_task

- **Route**: `GET /audit/tasks/{taskId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_audit_task(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `DescribeAuditTaskResponse`
- **Returns (raw)**: `ApiResult[DescribeAuditTaskResponse, DescribeAuditTaskErrorBody]`
- **Error**: `DescribeAuditTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeAuditTaskResponse` | `amazon_iot_core/models/describe_audit_task_response.py` |
| `DescribeAuditTaskErrorBody` | `amazon_iot_core/errors/describe_audit_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.describe_scheduled_audit

- **Route**: `GET /audit/scheduledaudits/{scheduledAuditName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_scheduled_audit(scheduled_audit_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scheduled_audit_name`
- **Params**: `scheduled_audit_name` — path `scheduledAuditName`
- **Returns (parsed)**: `DescribeScheduledAuditResponse`
- **Returns (raw)**: `ApiResult[DescribeScheduledAuditResponse, DescribeScheduledAuditErrorBody]`
- **Error**: `DescribeScheduledAuditErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeScheduledAuditResponse` | `amazon_iot_core/models/describe_scheduled_audit_response.py` |
| `DescribeScheduledAuditErrorBody` | `amazon_iot_core/errors/describe_scheduled_audit_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.list_audit_findings

- **Route**: `POST /audit/findings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_audit_findings(*, body: AuditFindingsRequest | AuditFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAuditFindingsResponse`
- **Returns (raw)**: `ApiResult[ListAuditFindingsResponse, ListAuditFindingsErrorBody]`
- **Error**: `ListAuditFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditFindingsRequest` | `amazon_iot_core/models/audit_findings_request.py` |
| `AuditFindingsRequestDict` | `amazon_iot_core/models/audit_findings_request.py` |
| `ListAuditFindingsResponse` | `amazon_iot_core/models/list_audit_findings_response.py` |
| `ListAuditFindingsErrorBody` | `amazon_iot_core/errors/list_audit_findings_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.list_audit_mitigation_actions_executions

- **Route**: `GET /audit/mitigationactions/executions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_audit_mitigation_actions_executions(task_id: str, finding_id: str, *, action_status: ActionStatusOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`, `finding_id`
- **Params**: `task_id` — query `taskId` · `finding_id` — query `findingId` · `action_status` — query `actionStatus` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAuditMitigationActionsExecutionsResponse`
- **Returns (raw)**: `ApiResult[ListAuditMitigationActionsExecutionsResponse, ListAuditMitigationActionsExecutionsErrorBody]`
- **Error**: `ListAuditMitigationActionsExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ActionStatusOrStr` | `amazon_iot_core/models/enums/action_status.py` |
| `ListAuditMitigationActionsExecutionsResponse` | `amazon_iot_core/models/list_audit_mitigation_actions_executions_response.py` |
| `ListAuditMitigationActionsExecutionsErrorBody` | `amazon_iot_core/errors/list_audit_mitigation_actions_executions_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.list_audit_mitigation_actions_tasks

- **Route**: `GET /audit/mitigationactions/tasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_audit_mitigation_actions_tasks(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, audit_task_id: str | None = None, finding_id: str | None = None, task_status: TaskStatusVariantCkopnpOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `startTime` · `end_time` — query `endTime` · `audit_task_id` — query `auditTaskId` · `finding_id` — query `findingId` · `task_status` — query `taskStatus` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListAuditMitigationActionsTasksResponse`
- **Returns (raw)**: `ApiResult[ListAuditMitigationActionsTasksResponse, ListAuditMitigationActionsTasksErrorBody]`
- **Error**: `ListAuditMitigationActionsTasksErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TaskStatusVariantCkopnpOrStr` | `amazon_iot_core/models/enums/task_status_variant_ckopnp.py` |
| `ListAuditMitigationActionsTasksResponse` | `amazon_iot_core/models/list_audit_mitigation_actions_tasks_response.py` |
| `ListAuditMitigationActionsTasksErrorBody` | `amazon_iot_core/errors/list_audit_mitigation_actions_tasks_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.list_audit_suppressions

- **Route**: `POST /audit/suppressions/list`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_audit_suppressions(*, body: AuditSuppressionsListRequest | AuditSuppressionsListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAuditSuppressionsResponse`
- **Returns (raw)**: `ApiResult[ListAuditSuppressionsResponse, ListAuditSuppressionsErrorBody]`
- **Error**: `ListAuditSuppressionsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppressionsListRequest` | `amazon_iot_core/models/audit_suppressions_list_request.py` |
| `AuditSuppressionsListRequestDict` | `amazon_iot_core/models/audit_suppressions_list_request.py` |
| `ListAuditSuppressionsResponse` | `amazon_iot_core/models/list_audit_suppressions_response.py` |
| `ListAuditSuppressionsErrorBody` | `amazon_iot_core/errors/list_audit_suppressions_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.list_audit_tasks

- **Route**: `GET /audit/tasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_audit_tasks(start_time: RFC3339DateTime, end_time: RFC3339DateTime, *, task_type: TaskTypeListAuditTasksOrStr | None = None, task_status: TaskStatusVariantCkopnpOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start_time`, `end_time`
- **Params**: `start_time` — query `startTime` · `end_time` — query `endTime` · `task_type` — query `taskType` · `task_status` — query `taskStatus` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListAuditTasksResponse`
- **Returns (raw)**: `ApiResult[ListAuditTasksResponse, ListAuditTasksErrorBody]`
- **Error**: `ListAuditTasksErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TaskTypeListAuditTasksOrStr` | `amazon_iot_core/models/enums/task_type_list_audit_tasks.py` |
| `TaskStatusVariantCkopnpOrStr` | `amazon_iot_core/models/enums/task_status_variant_ckopnp.py` |
| `ListAuditTasksResponse` | `amazon_iot_core/models/list_audit_tasks_response.py` |
| `ListAuditTasksErrorBody` | `amazon_iot_core/errors/list_audit_tasks_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.list_related_resources_for_audit_finding

- **Route**: `GET /audit/relatedResources`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_related_resources_for_audit_finding(finding_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `finding_id`
- **Params**: `finding_id` — query `findingId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListRelatedResourcesForAuditFindingResponse`
- **Returns (raw)**: `ApiResult[ListRelatedResourcesForAuditFindingResponse, ListRelatedResourcesForAuditFindingErrorBody]`
- **Error**: `ListRelatedResourcesForAuditFindingErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRelatedResourcesForAuditFindingResponse` | `amazon_iot_core/models/list_related_resources_for_audit_finding_response.py` |
| `ListRelatedResourcesForAuditFindingErrorBody` | `amazon_iot_core/errors/list_related_resources_for_audit_finding_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.list_scheduled_audits

- **Route**: `GET /audit/scheduledaudits`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_scheduled_audits(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListScheduledAuditsResponse`
- **Returns (raw)**: `ApiResult[ListScheduledAuditsResponse, ListScheduledAuditsErrorBody]`
- **Error**: `ListScheduledAuditsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListScheduledAuditsResponse` | `amazon_iot_core/models/list_scheduled_audits_response.py` |
| `ListScheduledAuditsErrorBody` | `amazon_iot_core/errors/list_scheduled_audits_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.start_audit_mitigation_actions_task

- **Route**: `POST /audit/mitigationactions/tasks/{taskId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_audit_mitigation_actions_task(task_id: str, *, body: AuditMitigationactionsTasksRequest | AuditMitigationactionsTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `body` — JSON body
- **Returns (parsed)**: `StartAuditMitigationActionsTaskResponse`
- **Returns (raw)**: `ApiResult[StartAuditMitigationActionsTaskResponse, StartAuditMitigationActionsTaskErrorBody]`
- **Error**: `StartAuditMitigationActionsTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditMitigationactionsTasksRequest` | `amazon_iot_core/models/audit_mitigationactions_tasks_request.py` |
| `AuditMitigationactionsTasksRequestDict` | `amazon_iot_core/models/audit_mitigationactions_tasks_request.py` |
| `StartAuditMitigationActionsTaskResponse` | `amazon_iot_core/models/start_audit_mitigation_actions_task_response.py` |
| `StartAuditMitigationActionsTaskErrorBody` | `amazon_iot_core/errors/start_audit_mitigation_actions_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.start_on_demand_audit_task

- **Route**: `POST /audit/tasks`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_on_demand_audit_task(*, body: AuditTasksRequest | AuditTasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartOnDemandAuditTaskResponse`
- **Returns (raw)**: `ApiResult[StartOnDemandAuditTaskResponse, StartOnDemandAuditTaskErrorBody]`
- **Error**: `StartOnDemandAuditTaskErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `LimitExceededException` [410] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditTasksRequest` | `amazon_iot_core/models/audit_tasks_request.py` |
| `AuditTasksRequestDict` | `amazon_iot_core/models/audit_tasks_request.py` |
| `StartOnDemandAuditTaskResponse` | `amazon_iot_core/models/start_on_demand_audit_task_response.py` |
| `StartOnDemandAuditTaskErrorBody` | `amazon_iot_core/errors/start_on_demand_audit_task_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `LimitExceededException` | `amazon_iot_core/models/limit_exceeded_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.update_account_audit_configuration

- **Route**: `PATCH /audit/configuration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_account_audit_configuration(*, body: AuditConfigurationRequest | AuditConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateAccountAuditConfigurationErrorBody]`
- **Error**: `UpdateAccountAuditConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditConfigurationRequest` | `amazon_iot_core/models/audit_configuration_request.py` |
| `AuditConfigurationRequestDict` | `amazon_iot_core/models/audit_configuration_request.py` |
| `UpdateAccountAuditConfigurationErrorBody` | `amazon_iot_core/errors/update_account_audit_configuration_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.update_audit_suppression

- **Route**: `PATCH /audit/suppressions/update`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_audit_suppression(*, body: AuditSuppression | AuditSuppressionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateAuditSuppressionErrorBody]`
- **Error**: `UpdateAuditSuppressionErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditSuppression` | `amazon_iot_core/models/audit_suppression.py` |
| `AuditSuppressionDict` | `amazon_iot_core/models/audit_suppression.py` |
| `UpdateAuditSuppressionErrorBody` | `amazon_iot_core/errors/update_audit_suppression_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

### client.audit.update_scheduled_audit

- **Route**: `PATCH /audit/scheduledaudits/{scheduledAuditName}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_scheduled_audit(scheduled_audit_name: str, *, body: AuditScheduledauditsRequestUpdateScheduledAudit | AuditScheduledauditsRequestUpdateScheduledAuditDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `scheduled_audit_name`
- **Params**: `scheduled_audit_name` — path `scheduledAuditName` · `body` — JSON body
- **Returns (parsed)**: `UpdateScheduledAuditResponse`
- **Returns (raw)**: `ApiResult[UpdateScheduledAuditResponse, UpdateScheduledAuditErrorBody]`
- **Error**: `UpdateScheduledAuditErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `ResourceNotFoundException` [404] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AuditScheduledauditsRequestUpdateScheduledAudit` | `amazon_iot_core/models/audit_scheduledaudits_request_update_scheduled_audit.py` |
| `AuditScheduledauditsRequestUpdateScheduledAuditDict` | `amazon_iot_core/models/audit_scheduledaudits_request_update_scheduled_audit.py` |
| `UpdateScheduledAuditResponse` | `amazon_iot_core/models/update_scheduled_audit_response.py` |
| `UpdateScheduledAuditErrorBody` | `amazon_iot_core/errors/update_scheduled_audit_error.py` |
| `InvalidRequestException` | `amazon_iot_core/models/invalid_request_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_core/models/resource_not_found_exception.py` |
| `InternalFailureException` | `amazon_iot_core/models/internal_failure_exception.py` |

