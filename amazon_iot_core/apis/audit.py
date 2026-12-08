from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.cancel_audit_mitigation_actions_task_error import (
    CancelAuditMitigationActionsTaskErrorBody,
    cancel_audit_mitigation_actions_task_error_mapper,
)
from ..errors.cancel_audit_task_error import CancelAuditTaskErrorBody, cancel_audit_task_error_mapper
from ..errors.create_audit_suppression_error import (
    CreateAuditSuppressionErrorBody,
    create_audit_suppression_error_mapper,
)
from ..errors.create_scheduled_audit_error import CreateScheduledAuditErrorBody, create_scheduled_audit_error_mapper
from ..errors.delete_account_audit_configuration_error import (
    DeleteAccountAuditConfigurationErrorBody,
    delete_account_audit_configuration_error_mapper,
)
from ..errors.delete_audit_suppression_error import (
    DeleteAuditSuppressionErrorBody,
    delete_audit_suppression_error_mapper,
)
from ..errors.delete_scheduled_audit_error import DeleteScheduledAuditErrorBody, delete_scheduled_audit_error_mapper
from ..errors.describe_account_audit_configuration_error import (
    DescribeAccountAuditConfigurationErrorBody,
    describe_account_audit_configuration_error_mapper,
)
from ..errors.describe_audit_finding_error import DescribeAuditFindingErrorBody, describe_audit_finding_error_mapper
from ..errors.describe_audit_mitigation_actions_task_error import (
    DescribeAuditMitigationActionsTaskErrorBody,
    describe_audit_mitigation_actions_task_error_mapper,
)
from ..errors.describe_audit_suppression_error import (
    DescribeAuditSuppressionErrorBody,
    describe_audit_suppression_error_mapper,
)
from ..errors.describe_audit_task_error import DescribeAuditTaskErrorBody, describe_audit_task_error_mapper
from ..errors.describe_scheduled_audit_error import (
    DescribeScheduledAuditErrorBody,
    describe_scheduled_audit_error_mapper,
)
from ..errors.list_audit_findings_error import ListAuditFindingsErrorBody, list_audit_findings_error_mapper
from ..errors.list_audit_mitigation_actions_executions_error import (
    ListAuditMitigationActionsExecutionsErrorBody,
    list_audit_mitigation_actions_executions_error_mapper,
)
from ..errors.list_audit_mitigation_actions_tasks_error import (
    ListAuditMitigationActionsTasksErrorBody,
    list_audit_mitigation_actions_tasks_error_mapper,
)
from ..errors.list_audit_suppressions_error import ListAuditSuppressionsErrorBody, list_audit_suppressions_error_mapper
from ..errors.list_audit_tasks_error import ListAuditTasksErrorBody, list_audit_tasks_error_mapper
from ..errors.list_related_resources_for_audit_finding_error import (
    ListRelatedResourcesForAuditFindingErrorBody,
    list_related_resources_for_audit_finding_error_mapper,
)
from ..errors.list_scheduled_audits_error import ListScheduledAuditsErrorBody, list_scheduled_audits_error_mapper
from ..errors.start_audit_mitigation_actions_task_error import (
    StartAuditMitigationActionsTaskErrorBody,
    start_audit_mitigation_actions_task_error_mapper,
)
from ..errors.start_on_demand_audit_task_error import (
    StartOnDemandAuditTaskErrorBody,
    start_on_demand_audit_task_error_mapper,
)
from ..errors.update_account_audit_configuration_error import (
    UpdateAccountAuditConfigurationErrorBody,
    update_account_audit_configuration_error_mapper,
)
from ..errors.update_audit_suppression_error import (
    UpdateAuditSuppressionErrorBody,
    update_audit_suppression_error_mapper,
)
from ..errors.update_scheduled_audit_error import UpdateScheduledAuditErrorBody, update_scheduled_audit_error_mapper
from ..models.audit_configuration_request import AuditConfigurationRequest, AuditConfigurationRequestDict
from ..models.audit_findings_request import AuditFindingsRequest, AuditFindingsRequestDict
from ..models.audit_mitigationactions_tasks_request import (
    AuditMitigationactionsTasksRequest,
    AuditMitigationactionsTasksRequestDict,
)
from ..models.audit_scheduledaudits_request import AuditScheduledauditsRequest, AuditScheduledauditsRequestDict
from ..models.audit_scheduledaudits_request_update_scheduled_audit import (
    AuditScheduledauditsRequestUpdateScheduledAudit,
    AuditScheduledauditsRequestUpdateScheduledAuditDict,
)
from ..models.audit_suppression import AuditSuppression, AuditSuppressionDict
from ..models.audit_suppressions_create_request import (
    AuditSuppressionsCreateRequest,
    AuditSuppressionsCreateRequestDict,
)
from ..models.audit_suppressions_delete_request import (
    AuditSuppressionsDeleteRequest,
    AuditSuppressionsDeleteRequestDict,
)
from ..models.audit_suppressions_describe_request import (
    AuditSuppressionsDescribeRequest,
    AuditSuppressionsDescribeRequestDict,
)
from ..models.audit_suppressions_list_request import AuditSuppressionsListRequest, AuditSuppressionsListRequestDict
from ..models.audit_tasks_request import AuditTasksRequest, AuditTasksRequestDict
from ..models.create_scheduled_audit_response import CreateScheduledAuditResponse
from ..models.describe_account_audit_configuration_response import DescribeAccountAuditConfigurationResponse
from ..models.describe_audit_finding_response import DescribeAuditFindingResponse
from ..models.describe_audit_mitigation_actions_task_response import DescribeAuditMitigationActionsTaskResponse
from ..models.describe_audit_suppression_response import DescribeAuditSuppressionResponse
from ..models.describe_audit_task_response import DescribeAuditTaskResponse
from ..models.describe_scheduled_audit_response import DescribeScheduledAuditResponse
from ..models.enums.action_status import ActionStatusOrStr
from ..models.enums.task_status_variant_ckopnp import TaskStatusVariantCkopnpOrStr
from ..models.enums.task_type_list_audit_tasks import TaskTypeListAuditTasksOrStr
from ..models.list_audit_findings_response import ListAuditFindingsResponse
from ..models.list_audit_mitigation_actions_executions_response import ListAuditMitigationActionsExecutionsResponse
from ..models.list_audit_mitigation_actions_tasks_response import ListAuditMitigationActionsTasksResponse
from ..models.list_audit_suppressions_response import ListAuditSuppressionsResponse
from ..models.list_audit_tasks_response import ListAuditTasksResponse
from ..models.list_related_resources_for_audit_finding_response import ListRelatedResourcesForAuditFindingResponse
from ..models.list_scheduled_audits_response import ListScheduledAuditsResponse
from ..models.start_audit_mitigation_actions_task_response import StartAuditMitigationActionsTaskResponse
from ..models.start_on_demand_audit_task_response import StartOnDemandAuditTaskResponse
from ..models.update_scheduled_audit_response import UpdateScheduledAuditResponse
from ..server.server import Server


class Audit:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AuditWithRawResponse(client, server, auth)

    def cancel_audit_mitigation_actions_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels a mitigation action task that is in progress. If the task is not in progress, an
        InvalidRequestException occurs. Requires permission to access the CancelAuditMitigationActionsTask action.

        Args:
            task_id: The unique identifier for the task that you want to cancel.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.cancel_audit_mitigation_actions_task(task_id, request_options=request_options)
        )

    def cancel_audit_task(self, task_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Cancels an audit that is in progress. The audit can be either scheduled or on demand. If the audit isn't in
        progress, an "InvalidRequestException" occurs. Requires permission to access the CancelAuditTask action.

        Args:
            task_id: The ID of the audit you want to cancel. You can only cancel an audit that is "IN_PROGRESS".
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.cancel_audit_task(task_id, request_options=request_options))

    def create_audit_suppression(
        self,
        *,
        body: AuditSuppressionsCreateRequest | AuditSuppressionsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates a Device Defender audit suppression. Requires permission to access the CreateAuditSuppression action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.create_audit_suppression(body=body, request_options=request_options))

    def create_scheduled_audit(
        self,
        scheduled_audit_name: str,
        *,
        body: AuditScheduledauditsRequest | AuditScheduledauditsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateScheduledAuditResponse:
        """Creates a scheduled audit that is run at a specified time interval. Requires permission to access the
        CreateScheduledAudit action.

        Args:
            scheduled_audit_name: The name you want to give to the scheduled audit. (Max. 128 chars)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.create_scheduled_audit(
                scheduled_audit_name, body=body, request_options=request_options
            ),
        )

    def delete_account_audit_configuration(
        self, *, delete_scheduled_audits: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Restores the default settings for Device Defender audits for this account. Any configuration data you entered
        is deleted and all audit checks are reset to disabled. Requires permission to access the
        DeleteAccountAuditConfiguration action.

        Args:
            delete_scheduled_audits: If true, all scheduled audits are deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_account_audit_configuration(
                delete_scheduled_audits=delete_scheduled_audits, request_options=request_options
            ),
        )

    def delete_audit_suppression(
        self,
        *,
        body: AuditSuppressionsDeleteRequest | AuditSuppressionsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a Device Defender audit suppression. Requires permission to access the DeleteAuditSuppression action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.delete_audit_suppression(body=body, request_options=request_options))

    def delete_scheduled_audit(
        self, scheduled_audit_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a scheduled audit. Requires permission to access the DeleteScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_scheduled_audit(scheduled_audit_name, request_options=request_options)
        )

    def describe_account_audit_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeAccountAuditConfigurationResponse:
        """Gets information about the Device Defender audit settings for this account. Settings include how audit
        notifications are sent and which audit checks are enabled or disabled. Requires permission to access the
        DescribeAccountAuditConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException ThrottlingException ``error`` is ``ThrottlingException |
                InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.describe_account_audit_configuration(request_options=request_options))

    def describe_audit_finding(
        self, finding_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeAuditFindingResponse:
        """Gets information about a single audit finding. Properties include the reason for noncompliance, the severity
        of the issue, and the start time when the audit that returned the finding. Requires permission to access the
        DescribeAuditFinding action.

        Args:
            finding_id: A unique identifier for a single audit finding. You can use this identifier to apply mitigation
                actions to the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_audit_finding(finding_id, request_options=request_options))

    def describe_audit_mitigation_actions_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeAuditMitigationActionsTaskResponse:
        """Gets information about an audit mitigation task that is used to apply mitigation actions to a set of audit
        findings. Properties include the actions being applied, the audit checks to which they're being applied, the
        task status, and aggregated task statistics.

        Args:
            task_id: The unique identifier for the audit mitigation task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_audit_mitigation_actions_task(task_id, request_options=request_options)
        )

    def describe_audit_suppression(
        self,
        *,
        body: AuditSuppressionsDescribeRequest | AuditSuppressionsDescribeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeAuditSuppressionResponse:
        """Gets information about a Device Defender audit suppression.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_audit_suppression(body=body, request_options=request_options))

    def describe_audit_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeAuditTaskResponse:
        """Gets information about a Device Defender audit. Requires permission to access the DescribeAuditTask action.

        Args:
            task_id: The ID of the audit whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_audit_task(task_id, request_options=request_options))

    def describe_scheduled_audit(
        self, scheduled_audit_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeScheduledAuditResponse:
        """Gets information about a scheduled audit. Requires permission to access the DescribeScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_scheduled_audit(scheduled_audit_name, request_options=request_options)
        )

    def list_audit_findings(
        self,
        *,
        body: AuditFindingsRequest | AuditFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAuditFindingsResponse:
        """Lists the findings (results) of a Device Defender audit or of the audits performed during a specified time
        period. (Findings are retained for 90 days.) Requires permission to access the ListAuditFindings action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.list_audit_findings(body=body, request_options=request_options))

    def list_audit_mitigation_actions_executions(
        self,
        task_id: str,
        finding_id: str,
        *,
        action_status: ActionStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAuditMitigationActionsExecutionsResponse:
        """Gets the status of audit mitigation action tasks that were executed. Requires permission to access the
        ListAuditMitigationActionsExecutions action.

        Args:
            task_id: Specify this filter to limit results to actions for a specific audit mitigation actions task.
            finding_id: Specify this filter to limit results to those that were applied to a specific audit finding.
            action_status: Specify this filter to limit results to those with a specific status.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_audit_mitigation_actions_executions(
                task_id,
                finding_id,
                action_status=action_status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_audit_mitigation_actions_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        audit_task_id: str | None = None,
        finding_id: str | None = None,
        task_status: TaskStatusVariantCkopnpOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAuditMitigationActionsTasksResponse:
        """Gets a list of audit mitigation action tasks that match the specified filters. Requires permission to access
        the ListAuditMitigationActionsTasks action.

        Args:
            start_time: Specify this filter to limit results to tasks that began on or after a specific date and time.
            end_time: Specify this filter to limit results to tasks that were completed or canceled on or before a
                specific date and time.
            audit_task_id: Specify this filter to limit results to tasks that were applied to results for a specific
                audit.
            finding_id: Specify this filter to limit results to tasks that were applied to a specific audit finding.
            task_status: Specify this filter to limit results to tasks that are in a specific state.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_audit_mitigation_actions_tasks(
                start_time,
                end_time,
                audit_task_id=audit_task_id,
                finding_id=finding_id,
                task_status=task_status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_audit_suppressions(
        self,
        *,
        body: AuditSuppressionsListRequest | AuditSuppressionsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAuditSuppressionsResponse:
        """Lists your Device Defender audit listings. Requires permission to access the ListAuditSuppressions action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.list_audit_suppressions(body=body, request_options=request_options))

    def list_audit_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        task_type: TaskTypeListAuditTasksOrStr | None = None,
        task_status: TaskStatusVariantCkopnpOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAuditTasksResponse:
        """Lists the Device Defender audits that have been performed during a given time period. Requires permission to
        access the ListAuditTasks action.

        Args:
            start_time: The beginning of the time period. Audit information is retained for a limited time (90 days).
                Requesting a start time prior to what is retained results in an "InvalidRequestException".
            end_time: The end of the time period.
            task_type: A filter to limit the output to the specified type of audit: can be one of "ON_DEMAND_AUDIT_TASK"
                or "SCHEDULED__AUDIT_TASK".
            task_status: A filter to limit the output to audits with the specified completion status: can be one of
                "IN_PROGRESS", "COMPLETED", "FAILED", or "CANCELED".
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_audit_tasks(
                start_time,
                end_time,
                task_type=task_type,
                task_status=task_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_related_resources_for_audit_finding(
        self,
        finding_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRelatedResourcesForAuditFindingResponse:
        """The related resources of an Audit finding. The following resources can be returned from calling this API:
        DEVICE_CERTIFICATE CA_CERTIFICATE IOT_POLICY COGNITO_IDENTITY_POOL CLIENT_ID ACCOUNT_SETTINGS ROLE_ALIAS
        IAM_ROLE ISSUER_CERTIFICATE This API is similar to DescribeAuditFinding's RelatedResources but provides
        pagination and is not limited to 10 resources. When calling DescribeAuditFinding for the intermediate CA revoked
        for active device certificates check, RelatedResources will not be populated. You must use this API,
        ListRelatedResourcesForAuditFinding, to list the certificates.

        Args:
            finding_id: The finding Id.
            next_token: A token that can be used to retrieve the next set of results, or null if there are no additional
                results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_related_resources_for_audit_finding(
                finding_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_scheduled_audits(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListScheduledAuditsResponse:
        """Lists all of your scheduled audits. Requires permission to access the ListScheduledAudits action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_scheduled_audits(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def start_audit_mitigation_actions_task(
        self,
        task_id: str,
        *,
        body: AuditMitigationactionsTasksRequest | AuditMitigationactionsTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAuditMitigationActionsTaskResponse:
        """Starts a task that applies a set of mitigation actions to the specified target. Requires permission to access
        the StartAuditMitigationActionsTask action.

        Args:
            task_id: A unique identifier for the task. You can use this identifier to check the status of the task or to
                cancel it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; TaskAlreadyExistsException; ThrottlingException
                LimitExceededException ``error`` is ``InvalidRequestException | LimitExceededException |
                InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.start_audit_mitigation_actions_task(
                task_id, body=body, request_options=request_options
            ),
        )

    def start_on_demand_audit_task(
        self,
        *,
        body: AuditTasksRequest | AuditTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartOnDemandAuditTaskResponse:
        """Starts an on-demand Device Defender audit. Requires permission to access the StartOnDemandAuditTask action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ``error`` is ``InvalidRequestException | LimitExceededException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.start_on_demand_audit_task(body=body, request_options=request_options))

    def update_account_audit_configuration(
        self,
        *,
        body: AuditConfigurationRequest | AuditConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Configures or reconfigures the Device Defender audit settings for this account. Settings include how audit
        notifications are sent and which audit checks are enabled or disabled. Requires permission to access the
        UpdateAccountAuditConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.update_account_audit_configuration(body=body, request_options=request_options)
        )

    def update_audit_suppression(
        self,
        *,
        body: AuditSuppression | AuditSuppressionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a Device Defender audit suppression.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.update_audit_suppression(body=body, request_options=request_options))

    def update_scheduled_audit(
        self,
        scheduled_audit_name: str,
        *,
        body: (
            AuditScheduledauditsRequestUpdateScheduledAudit | AuditScheduledauditsRequestUpdateScheduledAuditDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateScheduledAuditResponse:
        """Updates a scheduled audit, including which checks are performed and how often the audit takes place. Requires
        permission to access the UpdateScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit. (Max. 128 chars)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_scheduled_audit(
                scheduled_audit_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AuditWithRawResponse:
        return self._with_raw_response


class AsyncAudit:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAuditWithRawResponse(client, server, auth)

    async def cancel_audit_mitigation_actions_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels a mitigation action task that is in progress. If the task is not in progress, an
        InvalidRequestException occurs. Requires permission to access the CancelAuditMitigationActionsTask action.

        Args:
            task_id: The unique identifier for the task that you want to cancel.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_audit_mitigation_actions_task(task_id, request_options=request_options)
        )

    async def cancel_audit_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels an audit that is in progress. The audit can be either scheduled or on demand. If the audit isn't in
        progress, an "InvalidRequestException" occurs. Requires permission to access the CancelAuditTask action.

        Args:
            task_id: The ID of the audit you want to cancel. You can only cancel an audit that is "IN_PROGRESS".
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(await self._with_raw_response.cancel_audit_task(task_id, request_options=request_options))

    async def create_audit_suppression(
        self,
        *,
        body: AuditSuppressionsCreateRequest | AuditSuppressionsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates a Device Defender audit suppression. Requires permission to access the CreateAuditSuppression action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_audit_suppression(body=body, request_options=request_options)
        )

    async def create_scheduled_audit(
        self,
        scheduled_audit_name: str,
        *,
        body: AuditScheduledauditsRequest | AuditScheduledauditsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateScheduledAuditResponse:
        """Creates a scheduled audit that is run at a specified time interval. Requires permission to access the
        CreateScheduledAudit action.

        Args:
            scheduled_audit_name: The name you want to give to the scheduled audit. (Max. 128 chars)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_scheduled_audit(
                scheduled_audit_name, body=body, request_options=request_options
            ),
        )

    async def delete_account_audit_configuration(
        self, *, delete_scheduled_audits: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Restores the default settings for Device Defender audits for this account. Any configuration data you entered
        is deleted and all audit checks are reset to disabled. Requires permission to access the
        DeleteAccountAuditConfiguration action.

        Args:
            delete_scheduled_audits: If true, all scheduled audits are deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_account_audit_configuration(
                delete_scheduled_audits=delete_scheduled_audits, request_options=request_options
            ),
        )

    async def delete_audit_suppression(
        self,
        *,
        body: AuditSuppressionsDeleteRequest | AuditSuppressionsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a Device Defender audit suppression. Requires permission to access the DeleteAuditSuppression action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_audit_suppression(body=body, request_options=request_options)
        )

    async def delete_scheduled_audit(
        self, scheduled_audit_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a scheduled audit. Requires permission to access the DeleteScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_scheduled_audit(scheduled_audit_name, request_options=request_options)
        )

    async def describe_account_audit_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeAccountAuditConfigurationResponse:
        """Gets information about the Device Defender audit settings for this account. Settings include how audit
        notifications are sent and which audit checks are enabled or disabled. Requires permission to access the
        DescribeAccountAuditConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException ThrottlingException ``error`` is ``ThrottlingException |
                InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_account_audit_configuration(request_options=request_options)
        )

    async def describe_audit_finding(
        self, finding_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeAuditFindingResponse:
        """Gets information about a single audit finding. Properties include the reason for noncompliance, the severity
        of the issue, and the start time when the audit that returned the finding. Requires permission to access the
        DescribeAuditFinding action.

        Args:
            finding_id: A unique identifier for a single audit finding. You can use this identifier to apply mitigation
                actions to the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(await self._with_raw_response.describe_audit_finding(finding_id, request_options=request_options))

    async def describe_audit_mitigation_actions_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeAuditMitigationActionsTaskResponse:
        """Gets information about an audit mitigation task that is used to apply mitigation actions to a set of audit
        findings. Properties include the actions being applied, the audit checks to which they're being applied, the
        task status, and aggregated task statistics.

        Args:
            task_id: The unique identifier for the audit mitigation task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_audit_mitigation_actions_task(
                task_id, request_options=request_options
            ),
        )

    async def describe_audit_suppression(
        self,
        *,
        body: AuditSuppressionsDescribeRequest | AuditSuppressionsDescribeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeAuditSuppressionResponse:
        """Gets information about a Device Defender audit suppression.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_audit_suppression(body=body, request_options=request_options)
        )

    async def describe_audit_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeAuditTaskResponse:
        """Gets information about a Device Defender audit. Requires permission to access the DescribeAuditTask action.

        Args:
            task_id: The ID of the audit whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(await self._with_raw_response.describe_audit_task(task_id, request_options=request_options))

    async def describe_scheduled_audit(
        self, scheduled_audit_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeScheduledAuditResponse:
        """Gets information about a scheduled audit. Requires permission to access the DescribeScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_scheduled_audit(
                scheduled_audit_name, request_options=request_options
            ),
        )

    async def list_audit_findings(
        self,
        *,
        body: AuditFindingsRequest | AuditFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAuditFindingsResponse:
        """Lists the findings (results) of a Device Defender audit or of the audits performed during a specified time
        period. (Findings are retained for 90 days.) Requires permission to access the ListAuditFindings action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.list_audit_findings(body=body, request_options=request_options))

    async def list_audit_mitigation_actions_executions(
        self,
        task_id: str,
        finding_id: str,
        *,
        action_status: ActionStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAuditMitigationActionsExecutionsResponse:
        """Gets the status of audit mitigation action tasks that were executed. Requires permission to access the
        ListAuditMitigationActionsExecutions action.

        Args:
            task_id: Specify this filter to limit results to actions for a specific audit mitigation actions task.
            finding_id: Specify this filter to limit results to those that were applied to a specific audit finding.
            action_status: Specify this filter to limit results to those with a specific status.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_audit_mitigation_actions_executions(
                task_id,
                finding_id,
                action_status=action_status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_audit_mitigation_actions_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        audit_task_id: str | None = None,
        finding_id: str | None = None,
        task_status: TaskStatusVariantCkopnpOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAuditMitigationActionsTasksResponse:
        """Gets a list of audit mitigation action tasks that match the specified filters. Requires permission to access
        the ListAuditMitigationActionsTasks action.

        Args:
            start_time: Specify this filter to limit results to tasks that began on or after a specific date and time.
            end_time: Specify this filter to limit results to tasks that were completed or canceled on or before a
                specific date and time.
            audit_task_id: Specify this filter to limit results to tasks that were applied to results for a specific
                audit.
            finding_id: Specify this filter to limit results to tasks that were applied to a specific audit finding.
            task_status: Specify this filter to limit results to tasks that are in a specific state.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_audit_mitigation_actions_tasks(
                start_time,
                end_time,
                audit_task_id=audit_task_id,
                finding_id=finding_id,
                task_status=task_status,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_audit_suppressions(
        self,
        *,
        body: AuditSuppressionsListRequest | AuditSuppressionsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAuditSuppressionsResponse:
        """Lists your Device Defender audit listings. Requires permission to access the ListAuditSuppressions action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.list_audit_suppressions(body=body, request_options=request_options))

    async def list_audit_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        task_type: TaskTypeListAuditTasksOrStr | None = None,
        task_status: TaskStatusVariantCkopnpOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAuditTasksResponse:
        """Lists the Device Defender audits that have been performed during a given time period. Requires permission to
        access the ListAuditTasks action.

        Args:
            start_time: The beginning of the time period. Audit information is retained for a limited time (90 days).
                Requesting a start time prior to what is retained results in an "InvalidRequestException".
            end_time: The end of the time period.
            task_type: A filter to limit the output to the specified type of audit: can be one of "ON_DEMAND_AUDIT_TASK"
                or "SCHEDULED__AUDIT_TASK".
            task_status: A filter to limit the output to audits with the specified completion status: can be one of
                "IN_PROGRESS", "COMPLETED", "FAILED", or "CANCELED".
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_audit_tasks(
                start_time,
                end_time,
                task_type=task_type,
                task_status=task_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_related_resources_for_audit_finding(
        self,
        finding_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRelatedResourcesForAuditFindingResponse:
        """The related resources of an Audit finding. The following resources can be returned from calling this API:
        DEVICE_CERTIFICATE CA_CERTIFICATE IOT_POLICY COGNITO_IDENTITY_POOL CLIENT_ID ACCOUNT_SETTINGS ROLE_ALIAS
        IAM_ROLE ISSUER_CERTIFICATE This API is similar to DescribeAuditFinding's RelatedResources but provides
        pagination and is not limited to 10 resources. When calling DescribeAuditFinding for the intermediate CA revoked
        for active device certificates check, RelatedResources will not be populated. You must use this API,
        ListRelatedResourcesForAuditFinding, to list the certificates.

        Args:
            finding_id: The finding Id.
            next_token: A token that can be used to retrieve the next set of results, or null if there are no additional
                results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_related_resources_for_audit_finding(
                finding_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_scheduled_audits(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListScheduledAuditsResponse:
        """Lists all of your scheduled audits. Requires permission to access the ListScheduledAudits action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_scheduled_audits(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def start_audit_mitigation_actions_task(
        self,
        task_id: str,
        *,
        body: AuditMitigationactionsTasksRequest | AuditMitigationactionsTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAuditMitigationActionsTaskResponse:
        """Starts a task that applies a set of mitigation actions to the specified target. Requires permission to access
        the StartAuditMitigationActionsTask action.

        Args:
            task_id: A unique identifier for the task. You can use this identifier to check the status of the task or to
                cancel it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; TaskAlreadyExistsException; ThrottlingException
                LimitExceededException ``error`` is ``InvalidRequestException | LimitExceededException |
                InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_audit_mitigation_actions_task(
                task_id, body=body, request_options=request_options
            ),
        )

    async def start_on_demand_audit_task(
        self,
        *,
        body: AuditTasksRequest | AuditTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartOnDemandAuditTaskResponse:
        """Starts an on-demand Device Defender audit. Requires permission to access the StartOnDemandAuditTask action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ``error`` is ``InvalidRequestException | LimitExceededException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.start_on_demand_audit_task(body=body, request_options=request_options)
        )

    async def update_account_audit_configuration(
        self,
        *,
        body: AuditConfigurationRequest | AuditConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Configures or reconfigures the Device Defender audit settings for this account. Settings include how audit
        notifications are sent and which audit checks are enabled or disabled. Requires permission to access the
        UpdateAccountAuditConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_account_audit_configuration(body=body, request_options=request_options)
        )

    async def update_audit_suppression(
        self,
        *,
        body: AuditSuppression | AuditSuppressionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a Device Defender audit suppression.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_audit_suppression(body=body, request_options=request_options)
        )

    async def update_scheduled_audit(
        self,
        scheduled_audit_name: str,
        *,
        body: (
            AuditScheduledauditsRequestUpdateScheduledAudit | AuditScheduledauditsRequestUpdateScheduledAuditDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateScheduledAuditResponse:
        """Updates a scheduled audit, including which checks are performed and how often the audit takes place. Requires
        permission to access the UpdateScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit. (Max. 128 chars)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_scheduled_audit(
                scheduled_audit_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAuditWithRawResponse:
        return self._with_raw_response


class AuditWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_audit_mitigation_actions_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelAuditMitigationActionsTaskErrorBody]:
        """Cancels a mitigation action task that is in progress. If the task is not in progress, an
        InvalidRequestException occurs. Requires permission to access the CancelAuditMitigationActionsTask action.

        Args:
            task_id: The unique identifier for the task that you want to cancel.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/audit/mitigationactions/tasks/{taskId}/cancel"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_audit_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    def cancel_audit_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelAuditTaskErrorBody]:
        """Cancels an audit that is in progress. The audit can be either scheduled or on demand. If the audit isn't in
        progress, an "InvalidRequestException" occurs. Requires permission to access the CancelAuditTask action.

        Args:
            task_id: The ID of the audit you want to cancel. You can only cancel an audit that is "IN_PROGRESS".
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/audit/tasks/{taskId}/cancel"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_audit_task_error_mapper,
            request_options=request_options,
        )

    def create_audit_suppression(
        self,
        *,
        body: AuditSuppressionsCreateRequest | AuditSuppressionsCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateAuditSuppressionErrorBody]:
        """Creates a Device Defender audit suppression. Requires permission to access the CreateAuditSuppression action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/suppressions/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppressionsCreateRequest | AuditSuppressionsCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_audit_suppression_error_mapper,
            request_options=request_options,
        )

    def create_scheduled_audit(
        self,
        scheduled_audit_name: str,
        *,
        body: AuditScheduledauditsRequest | AuditScheduledauditsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateScheduledAuditResponse, CreateScheduledAuditErrorBody]:
        """Creates a scheduled audit that is run at a specified time interval. Requires permission to access the
        CreateScheduledAudit action.

        Args:
            scheduled_audit_name: The name you want to give to the scheduled audit. (Max. 128 chars)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/scheduledaudits/{scheduledAuditName}"),
            path_params=[param[str]("scheduledAuditName", scheduled_audit_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditScheduledauditsRequest | AuditScheduledauditsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateScheduledAuditResponse],
            error_mapper=create_scheduled_audit_error_mapper,
            request_options=request_options,
        )

    def delete_account_audit_configuration(
        self, *, delete_scheduled_audits: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAccountAuditConfigurationErrorBody]:
        """Restores the default settings for Device Defender audits for this account. Any configuration data you entered
        is deleted and all audit checks are reset to disabled. Requires permission to access the
        DeleteAccountAuditConfiguration action.

        Args:
            delete_scheduled_audits: If true, all scheduled audits are deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/audit/configuration"),
            query_params=[param[bool | None]("deleteScheduledAudits", delete_scheduled_audits)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_account_audit_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_audit_suppression(
        self,
        *,
        body: AuditSuppressionsDeleteRequest | AuditSuppressionsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAuditSuppressionErrorBody]:
        """Deletes a Device Defender audit suppression. Requires permission to access the DeleteAuditSuppression action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/suppressions/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppressionsDeleteRequest | AuditSuppressionsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_audit_suppression_error_mapper,
            request_options=request_options,
        )

    def delete_scheduled_audit(
        self, scheduled_audit_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteScheduledAuditErrorBody]:
        """Deletes a scheduled audit. Requires permission to access the DeleteScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/audit/scheduledaudits/{scheduledAuditName}"),
            path_params=[param[str]("scheduledAuditName", scheduled_audit_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_scheduled_audit_error_mapper,
            request_options=request_options,
        )

    def describe_account_audit_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAccountAuditConfigurationResponse, DescribeAccountAuditConfigurationErrorBody]:
        """Gets information about the Device Defender audit settings for this account. Settings include how audit
        notifications are sent and which audit checks are enabled or disabled. Requires permission to access the
        DescribeAccountAuditConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAccountAuditConfigurationResponse],
            error_mapper=describe_account_audit_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_audit_finding(
        self, finding_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAuditFindingResponse, DescribeAuditFindingErrorBody]:
        """Gets information about a single audit finding. Properties include the reason for noncompliance, the severity
        of the issue, and the start time when the audit that returned the finding. Requires permission to access the
        DescribeAuditFinding action.

        Args:
            finding_id: A unique identifier for a single audit finding. You can use this identifier to apply mitigation
                actions to the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/findings/{findingId}"),
            path_params=[param[str]("findingId", finding_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAuditFindingResponse],
            error_mapper=describe_audit_finding_error_mapper,
            request_options=request_options,
        )

    def describe_audit_mitigation_actions_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAuditMitigationActionsTaskResponse, DescribeAuditMitigationActionsTaskErrorBody]:
        """Gets information about an audit mitigation task that is used to apply mitigation actions to a set of audit
        findings. Properties include the actions being applied, the audit checks to which they're being applied, the
        task status, and aggregated task statistics.

        Args:
            task_id: The unique identifier for the audit mitigation task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/mitigationactions/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAuditMitigationActionsTaskResponse],
            error_mapper=describe_audit_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    def describe_audit_suppression(
        self,
        *,
        body: AuditSuppressionsDescribeRequest | AuditSuppressionsDescribeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeAuditSuppressionResponse, DescribeAuditSuppressionErrorBody]:
        """Gets information about a Device Defender audit suppression.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/suppressions/describe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppressionsDescribeRequest | AuditSuppressionsDescribeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAuditSuppressionResponse],
            error_mapper=describe_audit_suppression_error_mapper,
            request_options=request_options,
        )

    def describe_audit_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAuditTaskResponse, DescribeAuditTaskErrorBody]:
        """Gets information about a Device Defender audit. Requires permission to access the DescribeAuditTask action.

        Args:
            task_id: The ID of the audit whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeAuditTaskResponse],
            error_mapper=describe_audit_task_error_mapper,
            request_options=request_options,
        )

    def describe_scheduled_audit(
        self, scheduled_audit_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeScheduledAuditResponse, DescribeScheduledAuditErrorBody]:
        """Gets information about a scheduled audit. Requires permission to access the DescribeScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/scheduledaudits/{scheduledAuditName}"),
            path_params=[param[str]("scheduledAuditName", scheduled_audit_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeScheduledAuditResponse],
            error_mapper=describe_scheduled_audit_error_mapper,
            request_options=request_options,
        )

    def list_audit_findings(
        self,
        *,
        body: AuditFindingsRequest | AuditFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditFindingsResponse, ListAuditFindingsErrorBody]:
        """Lists the findings (results) of a Device Defender audit or of the audits performed during a specified time
        period. (Findings are retained for 90 days.) Requires permission to access the ListAuditFindings action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/findings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditFindingsRequest | AuditFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAuditFindingsResponse],
            error_mapper=list_audit_findings_error_mapper,
            request_options=request_options,
        )

    def list_audit_mitigation_actions_executions(
        self,
        task_id: str,
        finding_id: str,
        *,
        action_status: ActionStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditMitigationActionsExecutionsResponse, ListAuditMitigationActionsExecutionsErrorBody]:
        """Gets the status of audit mitigation action tasks that were executed. Requires permission to access the
        ListAuditMitigationActionsExecutions action.

        Args:
            task_id: Specify this filter to limit results to actions for a specific audit mitigation actions task.
            finding_id: Specify this filter to limit results to those that were applied to a specific audit finding.
            action_status: Specify this filter to limit results to those with a specific status.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/mitigationactions/executions"),
            query_params=[
                param[str]("taskId", task_id),
                param[str]("findingId", finding_id),
                param[ActionStatusOrStr | None]("actionStatus", action_status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAuditMitigationActionsExecutionsResponse],
            error_mapper=list_audit_mitigation_actions_executions_error_mapper,
            request_options=request_options,
        )

    def list_audit_mitigation_actions_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        audit_task_id: str | None = None,
        finding_id: str | None = None,
        task_status: TaskStatusVariantCkopnpOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditMitigationActionsTasksResponse, ListAuditMitigationActionsTasksErrorBody]:
        """Gets a list of audit mitigation action tasks that match the specified filters. Requires permission to access
        the ListAuditMitigationActionsTasks action.

        Args:
            start_time: Specify this filter to limit results to tasks that began on or after a specific date and time.
            end_time: Specify this filter to limit results to tasks that were completed or canceled on or before a
                specific date and time.
            audit_task_id: Specify this filter to limit results to tasks that were applied to results for a specific
                audit.
            finding_id: Specify this filter to limit results to tasks that were applied to a specific audit finding.
            task_status: Specify this filter to limit results to tasks that are in a specific state.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/mitigationactions/tasks"),
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str | None]("auditTaskId", audit_task_id),
                param[str | None]("findingId", finding_id),
                param[TaskStatusVariantCkopnpOrStr | None]("taskStatus", task_status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAuditMitigationActionsTasksResponse],
            error_mapper=list_audit_mitigation_actions_tasks_error_mapper,
            request_options=request_options,
        )

    def list_audit_suppressions(
        self,
        *,
        body: AuditSuppressionsListRequest | AuditSuppressionsListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditSuppressionsResponse, ListAuditSuppressionsErrorBody]:
        """Lists your Device Defender audit listings. Requires permission to access the ListAuditSuppressions action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/suppressions/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppressionsListRequest | AuditSuppressionsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAuditSuppressionsResponse],
            error_mapper=list_audit_suppressions_error_mapper,
            request_options=request_options,
        )

    def list_audit_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        task_type: TaskTypeListAuditTasksOrStr | None = None,
        task_status: TaskStatusVariantCkopnpOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditTasksResponse, ListAuditTasksErrorBody]:
        """Lists the Device Defender audits that have been performed during a given time period. Requires permission to
        access the ListAuditTasks action.

        Args:
            start_time: The beginning of the time period. Audit information is retained for a limited time (90 days).
                Requesting a start time prior to what is retained results in an "InvalidRequestException".
            end_time: The end of the time period.
            task_type: A filter to limit the output to the specified type of audit: can be one of "ON_DEMAND_AUDIT_TASK"
                or "SCHEDULED__AUDIT_TASK".
            task_status: A filter to limit the output to audits with the specified completion status: can be one of
                "IN_PROGRESS", "COMPLETED", "FAILED", or "CANCELED".
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/tasks"),
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[TaskTypeListAuditTasksOrStr | None]("taskType", task_type),
                param[TaskStatusVariantCkopnpOrStr | None]("taskStatus", task_status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAuditTasksResponse],
            error_mapper=list_audit_tasks_error_mapper,
            request_options=request_options,
        )

    def list_related_resources_for_audit_finding(
        self,
        finding_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRelatedResourcesForAuditFindingResponse, ListRelatedResourcesForAuditFindingErrorBody]:
        """The related resources of an Audit finding. The following resources can be returned from calling this API:
        DEVICE_CERTIFICATE CA_CERTIFICATE IOT_POLICY COGNITO_IDENTITY_POOL CLIENT_ID ACCOUNT_SETTINGS ROLE_ALIAS
        IAM_ROLE ISSUER_CERTIFICATE This API is similar to DescribeAuditFinding's RelatedResources but provides
        pagination and is not limited to 10 resources. When calling DescribeAuditFinding for the intermediate CA revoked
        for active device certificates check, RelatedResources will not be populated. You must use this API,
        ListRelatedResourcesForAuditFinding, to list the certificates.

        Args:
            finding_id: The finding Id.
            next_token: A token that can be used to retrieve the next set of results, or null if there are no additional
                results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/relatedResources"),
            query_params=[
                param[str]("findingId", finding_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRelatedResourcesForAuditFindingResponse],
            error_mapper=list_related_resources_for_audit_finding_error_mapper,
            request_options=request_options,
        )

    def list_scheduled_audits(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListScheduledAuditsResponse, ListScheduledAuditsErrorBody]:
        """Lists all of your scheduled audits. Requires permission to access the ListScheduledAudits action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/scheduledaudits"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListScheduledAuditsResponse],
            error_mapper=list_scheduled_audits_error_mapper,
            request_options=request_options,
        )

    def start_audit_mitigation_actions_task(
        self,
        task_id: str,
        *,
        body: AuditMitigationactionsTasksRequest | AuditMitigationactionsTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAuditMitigationActionsTaskResponse, StartAuditMitigationActionsTaskErrorBody]:
        """Starts a task that applies a set of mitigation actions to the specified target. Requires permission to access
        the StartAuditMitigationActionsTask action.

        Args:
            task_id: A unique identifier for the task. You can use this identifier to check the status of the task or to
                cancel it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/mitigationactions/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditMitigationactionsTasksRequest | AuditMitigationactionsTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAuditMitigationActionsTaskResponse],
            error_mapper=start_audit_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    def start_on_demand_audit_task(
        self,
        *,
        body: AuditTasksRequest | AuditTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOnDemandAuditTaskResponse, StartOnDemandAuditTaskErrorBody]:
        """Starts an on-demand Device Defender audit. Requires permission to access the StartOnDemandAuditTask action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditTasksRequest | AuditTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartOnDemandAuditTaskResponse],
            error_mapper=start_on_demand_audit_task_error_mapper,
            request_options=request_options,
        )

    def update_account_audit_configuration(
        self,
        *,
        body: AuditConfigurationRequest | AuditConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAccountAuditConfigurationErrorBody]:
        """Configures or reconfigures the Device Defender audit settings for this account. Settings include how audit
        notifications are sent and which audit checks are enabled or disabled. Requires permission to access the
        UpdateAccountAuditConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/audit/configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditConfigurationRequest | AuditConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_account_audit_configuration_error_mapper,
            request_options=request_options,
        )

    def update_audit_suppression(
        self,
        *,
        body: AuditSuppression | AuditSuppressionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAuditSuppressionErrorBody]:
        """Updates a Device Defender audit suppression.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/audit/suppressions/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppression | AuditSuppressionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_audit_suppression_error_mapper,
            request_options=request_options,
        )

    def update_scheduled_audit(
        self,
        scheduled_audit_name: str,
        *,
        body: (
            AuditScheduledauditsRequestUpdateScheduledAudit | AuditScheduledauditsRequestUpdateScheduledAuditDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateScheduledAuditResponse, UpdateScheduledAuditErrorBody]:
        """Updates a scheduled audit, including which checks are performed and how often the audit takes place. Requires
        permission to access the UpdateScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit. (Max. 128 chars)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/audit/scheduledaudits/{scheduledAuditName}"),
            path_params=[param[str]("scheduledAuditName", scheduled_audit_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AuditScheduledauditsRequestUpdateScheduledAudit
                    | AuditScheduledauditsRequestUpdateScheduledAuditDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateScheduledAuditResponse],
            error_mapper=update_scheduled_audit_error_mapper,
            request_options=request_options,
        )


class AsyncAuditWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_audit_mitigation_actions_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelAuditMitigationActionsTaskErrorBody]:
        """Cancels a mitigation action task that is in progress. If the task is not in progress, an
        InvalidRequestException occurs. Requires permission to access the CancelAuditMitigationActionsTask action.

        Args:
            task_id: The unique identifier for the task that you want to cancel.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/audit/mitigationactions/tasks/{taskId}/cancel"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_audit_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    async def cancel_audit_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelAuditTaskErrorBody]:
        """Cancels an audit that is in progress. The audit can be either scheduled or on demand. If the audit isn't in
        progress, an "InvalidRequestException" occurs. Requires permission to access the CancelAuditTask action.

        Args:
            task_id: The ID of the audit you want to cancel. You can only cancel an audit that is "IN_PROGRESS".
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/audit/tasks/{taskId}/cancel"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_audit_task_error_mapper,
            request_options=request_options,
        )

    async def create_audit_suppression(
        self,
        *,
        body: AuditSuppressionsCreateRequest | AuditSuppressionsCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateAuditSuppressionErrorBody]:
        """Creates a Device Defender audit suppression. Requires permission to access the CreateAuditSuppression action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/suppressions/create"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppressionsCreateRequest | AuditSuppressionsCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_audit_suppression_error_mapper,
            request_options=request_options,
        )

    async def create_scheduled_audit(
        self,
        scheduled_audit_name: str,
        *,
        body: AuditScheduledauditsRequest | AuditScheduledauditsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateScheduledAuditResponse, CreateScheduledAuditErrorBody]:
        """Creates a scheduled audit that is run at a specified time interval. Requires permission to access the
        CreateScheduledAudit action.

        Args:
            scheduled_audit_name: The name you want to give to the scheduled audit. (Max. 128 chars)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/scheduledaudits/{scheduledAuditName}"),
            path_params=[param[str]("scheduledAuditName", scheduled_audit_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditScheduledauditsRequest | AuditScheduledauditsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateScheduledAuditResponse],
            error_mapper=create_scheduled_audit_error_mapper,
            request_options=request_options,
        )

    async def delete_account_audit_configuration(
        self, *, delete_scheduled_audits: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAccountAuditConfigurationErrorBody]:
        """Restores the default settings for Device Defender audits for this account. Any configuration data you entered
        is deleted and all audit checks are reset to disabled. Requires permission to access the
        DeleteAccountAuditConfiguration action.

        Args:
            delete_scheduled_audits: If true, all scheduled audits are deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/audit/configuration"),
            query_params=[param[bool | None]("deleteScheduledAudits", delete_scheduled_audits)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_account_audit_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_audit_suppression(
        self,
        *,
        body: AuditSuppressionsDeleteRequest | AuditSuppressionsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAuditSuppressionErrorBody]:
        """Deletes a Device Defender audit suppression. Requires permission to access the DeleteAuditSuppression action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/suppressions/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppressionsDeleteRequest | AuditSuppressionsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_audit_suppression_error_mapper,
            request_options=request_options,
        )

    async def delete_scheduled_audit(
        self, scheduled_audit_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteScheduledAuditErrorBody]:
        """Deletes a scheduled audit. Requires permission to access the DeleteScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/audit/scheduledaudits/{scheduledAuditName}"),
            path_params=[param[str]("scheduledAuditName", scheduled_audit_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_scheduled_audit_error_mapper,
            request_options=request_options,
        )

    async def describe_account_audit_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAccountAuditConfigurationResponse, DescribeAccountAuditConfigurationErrorBody]:
        """Gets information about the Device Defender audit settings for this account. Settings include how audit
        notifications are sent and which audit checks are enabled or disabled. Requires permission to access the
        DescribeAccountAuditConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/configuration"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAccountAuditConfigurationResponse],
            error_mapper=describe_account_audit_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_audit_finding(
        self, finding_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAuditFindingResponse, DescribeAuditFindingErrorBody]:
        """Gets information about a single audit finding. Properties include the reason for noncompliance, the severity
        of the issue, and the start time when the audit that returned the finding. Requires permission to access the
        DescribeAuditFinding action.

        Args:
            finding_id: A unique identifier for a single audit finding. You can use this identifier to apply mitigation
                actions to the finding.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/findings/{findingId}"),
            path_params=[param[str]("findingId", finding_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAuditFindingResponse],
            error_mapper=describe_audit_finding_error_mapper,
            request_options=request_options,
        )

    async def describe_audit_mitigation_actions_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAuditMitigationActionsTaskResponse, DescribeAuditMitigationActionsTaskErrorBody]:
        """Gets information about an audit mitigation task that is used to apply mitigation actions to a set of audit
        findings. Properties include the actions being applied, the audit checks to which they're being applied, the
        task status, and aggregated task statistics.

        Args:
            task_id: The unique identifier for the audit mitigation task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/mitigationactions/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAuditMitigationActionsTaskResponse],
            error_mapper=describe_audit_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    async def describe_audit_suppression(
        self,
        *,
        body: AuditSuppressionsDescribeRequest | AuditSuppressionsDescribeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeAuditSuppressionResponse, DescribeAuditSuppressionErrorBody]:
        """Gets information about a Device Defender audit suppression.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/suppressions/describe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppressionsDescribeRequest | AuditSuppressionsDescribeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAuditSuppressionResponse],
            error_mapper=describe_audit_suppression_error_mapper,
            request_options=request_options,
        )

    async def describe_audit_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeAuditTaskResponse, DescribeAuditTaskErrorBody]:
        """Gets information about a Device Defender audit. Requires permission to access the DescribeAuditTask action.

        Args:
            task_id: The ID of the audit whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeAuditTaskResponse],
            error_mapper=describe_audit_task_error_mapper,
            request_options=request_options,
        )

    async def describe_scheduled_audit(
        self, scheduled_audit_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeScheduledAuditResponse, DescribeScheduledAuditErrorBody]:
        """Gets information about a scheduled audit. Requires permission to access the DescribeScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit whose information you want to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/scheduledaudits/{scheduledAuditName}"),
            path_params=[param[str]("scheduledAuditName", scheduled_audit_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeScheduledAuditResponse],
            error_mapper=describe_scheduled_audit_error_mapper,
            request_options=request_options,
        )

    async def list_audit_findings(
        self,
        *,
        body: AuditFindingsRequest | AuditFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditFindingsResponse, ListAuditFindingsErrorBody]:
        """Lists the findings (results) of a Device Defender audit or of the audits performed during a specified time
        period. (Findings are retained for 90 days.) Requires permission to access the ListAuditFindings action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/findings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditFindingsRequest | AuditFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAuditFindingsResponse],
            error_mapper=list_audit_findings_error_mapper,
            request_options=request_options,
        )

    async def list_audit_mitigation_actions_executions(
        self,
        task_id: str,
        finding_id: str,
        *,
        action_status: ActionStatusOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditMitigationActionsExecutionsResponse, ListAuditMitigationActionsExecutionsErrorBody]:
        """Gets the status of audit mitigation action tasks that were executed. Requires permission to access the
        ListAuditMitigationActionsExecutions action.

        Args:
            task_id: Specify this filter to limit results to actions for a specific audit mitigation actions task.
            finding_id: Specify this filter to limit results to those that were applied to a specific audit finding.
            action_status: Specify this filter to limit results to those with a specific status.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/mitigationactions/executions"),
            query_params=[
                param[str]("taskId", task_id),
                param[str]("findingId", finding_id),
                param[ActionStatusOrStr | None]("actionStatus", action_status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAuditMitigationActionsExecutionsResponse],
            error_mapper=list_audit_mitigation_actions_executions_error_mapper,
            request_options=request_options,
        )

    async def list_audit_mitigation_actions_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        audit_task_id: str | None = None,
        finding_id: str | None = None,
        task_status: TaskStatusVariantCkopnpOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditMitigationActionsTasksResponse, ListAuditMitigationActionsTasksErrorBody]:
        """Gets a list of audit mitigation action tasks that match the specified filters. Requires permission to access
        the ListAuditMitigationActionsTasks action.

        Args:
            start_time: Specify this filter to limit results to tasks that began on or after a specific date and time.
            end_time: Specify this filter to limit results to tasks that were completed or canceled on or before a
                specific date and time.
            audit_task_id: Specify this filter to limit results to tasks that were applied to results for a specific
                audit.
            finding_id: Specify this filter to limit results to tasks that were applied to a specific audit finding.
            task_status: Specify this filter to limit results to tasks that are in a specific state.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/mitigationactions/tasks"),
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[str | None]("auditTaskId", audit_task_id),
                param[str | None]("findingId", finding_id),
                param[TaskStatusVariantCkopnpOrStr | None]("taskStatus", task_status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAuditMitigationActionsTasksResponse],
            error_mapper=list_audit_mitigation_actions_tasks_error_mapper,
            request_options=request_options,
        )

    async def list_audit_suppressions(
        self,
        *,
        body: AuditSuppressionsListRequest | AuditSuppressionsListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditSuppressionsResponse, ListAuditSuppressionsErrorBody]:
        """Lists your Device Defender audit listings. Requires permission to access the ListAuditSuppressions action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/suppressions/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppressionsListRequest | AuditSuppressionsListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAuditSuppressionsResponse],
            error_mapper=list_audit_suppressions_error_mapper,
            request_options=request_options,
        )

    async def list_audit_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        task_type: TaskTypeListAuditTasksOrStr | None = None,
        task_status: TaskStatusVariantCkopnpOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuditTasksResponse, ListAuditTasksErrorBody]:
        """Lists the Device Defender audits that have been performed during a given time period. Requires permission to
        access the ListAuditTasks action.

        Args:
            start_time: The beginning of the time period. Audit information is retained for a limited time (90 days).
                Requesting a start time prior to what is retained results in an "InvalidRequestException".
            end_time: The end of the time period.
            task_type: A filter to limit the output to the specified type of audit: can be one of "ON_DEMAND_AUDIT_TASK"
                or "SCHEDULED__AUDIT_TASK".
            task_status: A filter to limit the output to audits with the specified completion status: can be one of
                "IN_PROGRESS", "COMPLETED", "FAILED", or "CANCELED".
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/tasks"),
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[TaskTypeListAuditTasksOrStr | None]("taskType", task_type),
                param[TaskStatusVariantCkopnpOrStr | None]("taskStatus", task_status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAuditTasksResponse],
            error_mapper=list_audit_tasks_error_mapper,
            request_options=request_options,
        )

    async def list_related_resources_for_audit_finding(
        self,
        finding_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRelatedResourcesForAuditFindingResponse, ListRelatedResourcesForAuditFindingErrorBody]:
        """The related resources of an Audit finding. The following resources can be returned from calling this API:
        DEVICE_CERTIFICATE CA_CERTIFICATE IOT_POLICY COGNITO_IDENTITY_POOL CLIENT_ID ACCOUNT_SETTINGS ROLE_ALIAS
        IAM_ROLE ISSUER_CERTIFICATE This API is similar to DescribeAuditFinding's RelatedResources but provides
        pagination and is not limited to 10 resources. When calling DescribeAuditFinding for the intermediate CA revoked
        for active device certificates check, RelatedResources will not be populated. You must use this API,
        ListRelatedResourcesForAuditFinding, to list the certificates.

        Args:
            finding_id: The finding Id.
            next_token: A token that can be used to retrieve the next set of results, or null if there are no additional
                results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/relatedResources"),
            query_params=[
                param[str]("findingId", finding_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRelatedResourcesForAuditFindingResponse],
            error_mapper=list_related_resources_for_audit_finding_error_mapper,
            request_options=request_options,
        )

    async def list_scheduled_audits(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListScheduledAuditsResponse, ListScheduledAuditsErrorBody]:
        """Lists all of your scheduled audits. Requires permission to access the ListScheduledAudits action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/audit/scheduledaudits"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListScheduledAuditsResponse],
            error_mapper=list_scheduled_audits_error_mapper,
            request_options=request_options,
        )

    async def start_audit_mitigation_actions_task(
        self,
        task_id: str,
        *,
        body: AuditMitigationactionsTasksRequest | AuditMitigationactionsTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAuditMitigationActionsTaskResponse, StartAuditMitigationActionsTaskErrorBody]:
        """Starts a task that applies a set of mitigation actions to the specified target. Requires permission to access
        the StartAuditMitigationActionsTask action.

        Args:
            task_id: A unique identifier for the task. You can use this identifier to check the status of the task or to
                cancel it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/mitigationactions/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditMitigationactionsTasksRequest | AuditMitigationactionsTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAuditMitigationActionsTaskResponse],
            error_mapper=start_audit_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    async def start_on_demand_audit_task(
        self,
        *,
        body: AuditTasksRequest | AuditTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartOnDemandAuditTaskResponse, StartOnDemandAuditTaskErrorBody]:
        """Starts an on-demand Device Defender audit. Requires permission to access the StartOnDemandAuditTask action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/audit/tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditTasksRequest | AuditTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartOnDemandAuditTaskResponse],
            error_mapper=start_on_demand_audit_task_error_mapper,
            request_options=request_options,
        )

    async def update_account_audit_configuration(
        self,
        *,
        body: AuditConfigurationRequest | AuditConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAccountAuditConfigurationErrorBody]:
        """Configures or reconfigures the Device Defender audit settings for this account. Settings include how audit
        notifications are sent and which audit checks are enabled or disabled. Requires permission to access the
        UpdateAccountAuditConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/audit/configuration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditConfigurationRequest | AuditConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_account_audit_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_audit_suppression(
        self,
        *,
        body: AuditSuppression | AuditSuppressionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAuditSuppressionErrorBody]:
        """Updates a Device Defender audit suppression.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/audit/suppressions/update"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AuditSuppression | AuditSuppressionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_audit_suppression_error_mapper,
            request_options=request_options,
        )

    async def update_scheduled_audit(
        self,
        scheduled_audit_name: str,
        *,
        body: (
            AuditScheduledauditsRequestUpdateScheduledAudit | AuditScheduledauditsRequestUpdateScheduledAuditDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateScheduledAuditResponse, UpdateScheduledAuditErrorBody]:
        """Updates a scheduled audit, including which checks are performed and how often the audit takes place. Requires
        permission to access the UpdateScheduledAudit action.

        Args:
            scheduled_audit_name: The name of the scheduled audit. (Max. 128 chars)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/audit/scheduledaudits/{scheduledAuditName}"),
            path_params=[param[str]("scheduledAuditName", scheduled_audit_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AuditScheduledauditsRequestUpdateScheduledAudit
                    | AuditScheduledauditsRequestUpdateScheduledAuditDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateScheduledAuditResponse],
            error_mapper=update_scheduled_audit_error_mapper,
            request_options=request_options,
        )
