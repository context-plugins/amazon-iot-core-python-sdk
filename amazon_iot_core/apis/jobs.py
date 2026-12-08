from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.associate_targets_with_job_error import (
    AssociateTargetsWithJobErrorBody,
    associate_targets_with_job_error_mapper,
)
from ..errors.cancel_job_error import CancelJobErrorBody, cancel_job_error_mapper
from ..errors.create_job_error import CreateJobErrorBody, create_job_error_mapper
from ..errors.delete_job_error import DeleteJobErrorBody, delete_job_error_mapper
from ..errors.describe_job_error import DescribeJobErrorBody, describe_job_error_mapper
from ..errors.describe_job_execution_error import DescribeJobExecutionErrorBody, describe_job_execution_error_mapper
from ..errors.get_job_document_error import GetJobDocumentErrorBody, get_job_document_error_mapper
from ..errors.list_job_executions_for_job_error import (
    ListJobExecutionsForJobErrorBody,
    list_job_executions_for_job_error_mapper,
)
from ..errors.list_job_executions_for_thing_error import (
    ListJobExecutionsForThingErrorBody,
    list_job_executions_for_thing_error_mapper,
)
from ..errors.list_jobs_error import ListJobsErrorBody, list_jobs_error_mapper
from ..errors.start_next_pending_job_execution_error import (
    StartNextPendingJobExecutionErrorBody,
    start_next_pending_job_execution_error_mapper,
)
from ..errors.update_job_error import UpdateJobErrorBody, update_job_error_mapper
from ..errors.update_job_execution_error import UpdateJobExecutionErrorBody, update_job_execution_error_mapper
from ..models.associate_targets_with_job_response import AssociateTargetsWithJobResponse
from ..models.cancel_job_response import CancelJobResponse
from ..models.create_job_response import CreateJobResponse
from ..models.describe_job_execution_response import DescribeJobExecutionResponse
from ..models.describe_job_response import DescribeJobResponse
from ..models.enums.status_list_jobs import StatusListJobsOrStr
from ..models.enums.status_variant_keydvk import StatusVariantKeydvkOrStr
from ..models.enums.target_selection_list_jobs import TargetSelectionListJobsOrStr
from ..models.get_job_document_response import GetJobDocumentResponse
from ..models.jobs_cancel_request import JobsCancelRequest, JobsCancelRequestDict
from ..models.jobs_request import JobsRequest, JobsRequestDict
from ..models.jobs_request_update_job import JobsRequestUpdateJob, JobsRequestUpdateJobDict
from ..models.jobs_targets_request import JobsTargetsRequest, JobsTargetsRequestDict
from ..models.list_job_executions_for_job_response import ListJobExecutionsForJobResponse
from ..models.list_job_executions_for_thing_response import ListJobExecutionsForThingResponse
from ..models.list_jobs_response import ListJobsResponse
from ..models.start_next_pending_job_execution_response import StartNextPendingJobExecutionResponse
from ..models.things_jobs_next_request import ThingsJobsNextRequest, ThingsJobsNextRequestDict
from ..models.things_jobs_request import ThingsJobsRequest, ThingsJobsRequestDict
from ..models.update_job_execution_response import UpdateJobExecutionResponse
from ..server.server import Server


class Jobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = JobsWithRawResponse(client, server, auth)

    def associate_targets_with_job(
        self,
        job_id: str,
        *,
        namespace_id: str | None = None,
        body: JobsTargetsRequest | JobsTargetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateTargetsWithJobResponse:
        """Associates a group with a continuous job. The following criteria must be met: The job must have been created
        with the targetSelection field set to "CONTINUOUS". The job status must currently be "IN_PROGRESS". The total
        number of targets associated with a job must not exceed 100. Requires permission to access the
        AssociateTargetsWithJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException LimitExceededException ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                LimitExceededException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_targets_with_job(
                job_id, namespace_id=namespace_id, body=body, request_options=request_options
            ),
        )

    def cancel_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        body: JobsCancelRequest | JobsCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CancelJobResponse:
        """Cancels a job. Requires permission to access the CancelJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            force: (Optional) If true job executions with status "IN_PROGRESS" and "QUEUED" are canceled, otherwise only
                job executions with status "QUEUED" are canceled. The default is false. Canceling a job which is
                "IN_PROGRESS", will cause a device which is executing the job to be unable to update the job execution
                status. Use caution and ensure that each device executing a job which is canceled is able to recover to
                a valid state.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException LimitExceededException ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                LimitExceededException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_job(job_id, force=force, body=body, request_options=request_options)
        )

    def create_job(
        self,
        job_id: str,
        *,
        body: JobsRequest | JobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateJobResponse:
        """Creates a job. Requires permission to access the CreateJob action.

        Args:
            job_id: A job identifier which must be unique for your account. We recommend using a UUID. Alpha-numeric
                characters, "-" and "_" are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException LimitExceededException ResourceAlreadyExistsException
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | ResourceAlreadyExistsException | LimitExceededException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_job(job_id, body=body, request_options=request_options))

    def delete_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a job and its related job executions. Deleting a job may take time, depending on the number of job
        executions created for the job and various other factors. While the job is being deleted, the status of the job
        will be shown as "DELETION_IN_PROGRESS". Attempting to delete or cancel a job whose status is already
        "DELETION_IN_PROGRESS" will result in an error. Only 10 jobs may have status "DELETION_IN_PROGRESS" at the same
        time, or a LimitExceededException will occur. Requires permission to access the DeleteJob action.

        Args:
            job_id: The ID of the job to be deleted. After a job deletion is completed, you may reuse this jobId when
                you create a new job. However, this is not recommended, and you must ensure that your devices are not
                using the jobId to refer to the deleted job.
            force: (Optional) When true, you can delete a job which is "IN_PROGRESS". Otherwise, you can only delete a
                job which is in a terminal state ("COMPLETED" or "CANCELED") or an exception will occur. The default is
                false. Deleting a job which is "IN_PROGRESS", will cause a device which is executing the job to be
                unable to access job information or update the job execution status. Use caution and ensure that each
                device executing a job which is deleted is able to recover to a valid state.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException InvalidStateTransitionException
                LimitExceededException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InvalidStateTransitionException |
                LimitExceededException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_job(
                job_id, force=force, namespace_id=namespace_id, request_options=request_options
            ),
        )

    def describe_job(
        self,
        job_id: str,
        *,
        before_substitution: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeJobResponse:
        """Describes a job. Requires permission to access the DescribeJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            before_substitution: Provides a view of the job document before and after the substitution parameters have
                been resolved with their exact values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_job(
                job_id, before_substitution=before_substitution, request_options=request_options
            ),
        )

    def describe_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeJobExecutionResponse:
        """Describes a job execution. Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_job_execution(
                job_id, thing_name, execution_number=execution_number, request_options=request_options
            ),
        )

    def get_job_document(
        self,
        job_id: str,
        *,
        before_substitution: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetJobDocumentResponse:
        """Gets a job document. Requires permission to access the GetJobDocument action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            before_substitution: Provides a view of the job document before and after the substitution parameters have
                been resolved with their exact values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_job_document(
                job_id, before_substitution=before_substitution, request_options=request_options
            ),
        )

    def list_job_executions_for_job(
        self,
        job_id: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForJobResponse:
        """Lists the job executions for a job. Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_job_executions_for_job(
                job_id, status=status, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_job_executions_for_thing(
        self,
        thing_name: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForThingResponse:
        """Lists the job executions for the specified thing. Requires permission to access the ListJobExecutionsForThing
        action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            job_id: The unique identifier you assigned to this job when it was created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_job_executions_for_thing(
                thing_name,
                status=status,
                namespace_id=namespace_id,
                max_results=max_results,
                next_token=next_token,
                job_id=job_id,
                request_options=request_options,
            ),
        )

    def list_jobs(
        self,
        *,
        status: StatusListJobsOrStr | None = None,
        target_selection: TargetSelectionListJobsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        thing_group_name: str | None = None,
        thing_group_id: str | None = None,
        namespace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """Lists jobs. Requires permission to access the ListJobs action.

        Args:
            status: An optional filter that lets you search for jobs that have the specified status.
            target_selection: Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all
                those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also be
                run on a thing when a change is detected in a target. For example, a job will run on a thing when the
                thing is added to a target group, even after the job was completed by all things originally in the
                group. We recommend that you use continuous jobs instead of snapshot jobs for dynamic thing group
                targets. By using continuous jobs, devices that join the group receive the job execution even after the
                jo
            max_results: The maximum number of results to return per request.
            next_token: The token to retrieve the next set of results.
            thing_group_name: A filter that limits the returned jobs to those for the specified group.
            thing_group_id: A filter that limits the returned jobs to those for the specified group.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_jobs(
                status=status,
                target_selection=target_selection,
                max_results=max_results,
                next_token=next_token,
                thing_group_name=thing_group_name,
                thing_group_id=thing_group_id,
                namespace_id=namespace_id,
                request_options=request_options,
            ),
        )

    def start_next_pending_job_execution(
        self,
        thing_name: str,
        *,
        body: ThingsJobsNextRequest | ThingsJobsNextRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartNextPendingJobExecutionResponse:
        """Gets and starts the next pending (status IN_PROGRESS or QUEUED) job execution for a thing. Requires
        permission to access the StartNextPendingJobExecution action.

        Args:
            thing_name: The name of the thing associated with the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ``error`` is ``CertificateValidationException |
                ResourceNotFoundException | DataJobsIotThrottlingException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.start_next_pending_job_execution(
                thing_name, body=body, request_options=request_options
            ),
        )

    def update_job(
        self,
        job_id: str,
        *,
        namespace_id: str | None = None,
        body: JobsRequestUpdateJob | JobsRequestUpdateJobDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates supported fields of the specified job. Requires permission to access the UpdateJob action.

        Args:
            job_id: The ID of the job to be updated.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_job(
                job_id, namespace_id=namespace_id, body=body, request_options=request_options
            ),
        )

    def update_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        body: ThingsJobsRequest | ThingsJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateJobExecutionResponse:
        """Updates the status of a job execution. Requires permission to access the UpdateJobExecution action.

        Args:
            job_id: The unique identifier assigned to this job when it was created.
            thing_name: The name of the thing associated with the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException InvalidStateTransitionException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ``error`` is
                ``CertificateValidationException | ResourceNotFoundException |
                DataJobsIotInvalidStateTransitionException | DataJobsIotThrottlingException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_job_execution(job_id, thing_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> JobsWithRawResponse:
        return self._with_raw_response


class AsyncJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncJobsWithRawResponse(client, server, auth)

    async def associate_targets_with_job(
        self,
        job_id: str,
        *,
        namespace_id: str | None = None,
        body: JobsTargetsRequest | JobsTargetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateTargetsWithJobResponse:
        """Associates a group with a continuous job. The following criteria must be met: The job must have been created
        with the targetSelection field set to "CONTINUOUS". The job status must currently be "IN_PROGRESS". The total
        number of targets associated with a job must not exceed 100. Requires permission to access the
        AssociateTargetsWithJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException LimitExceededException ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                LimitExceededException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_targets_with_job(
                job_id, namespace_id=namespace_id, body=body, request_options=request_options
            ),
        )

    async def cancel_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        body: JobsCancelRequest | JobsCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CancelJobResponse:
        """Cancels a job. Requires permission to access the CancelJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            force: (Optional) If true job executions with status "IN_PROGRESS" and "QUEUED" are canceled, otherwise only
                job executions with status "QUEUED" are canceled. The default is false. Canceling a job which is
                "IN_PROGRESS", will cause a device which is executing the job to be unable to update the job execution
                status. Use caution and ensure that each device executing a job which is canceled is able to recover to
                a valid state.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException LimitExceededException ResourceNotFoundException
                ServiceUnavailableException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                LimitExceededException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_job(job_id, force=force, body=body, request_options=request_options)
        )

    async def create_job(
        self,
        job_id: str,
        *,
        body: JobsRequest | JobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateJobResponse:
        """Creates a job. Requires permission to access the CreateJob action.

        Args:
            job_id: A job identifier which must be unique for your account. We recommend using a UUID. Alpha-numeric
                characters, "-" and "_" are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException LimitExceededException ResourceAlreadyExistsException
                ResourceNotFoundException ServiceUnavailableException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | ResourceAlreadyExistsException | LimitExceededException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_job(job_id, body=body, request_options=request_options))

    async def delete_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes a job and its related job executions. Deleting a job may take time, depending on the number of job
        executions created for the job and various other factors. While the job is being deleted, the status of the job
        will be shown as "DELETION_IN_PROGRESS". Attempting to delete or cancel a job whose status is already
        "DELETION_IN_PROGRESS" will result in an error. Only 10 jobs may have status "DELETION_IN_PROGRESS" at the same
        time, or a LimitExceededException will occur. Requires permission to access the DeleteJob action.

        Args:
            job_id: The ID of the job to be deleted. After a job deletion is completed, you may reuse this jobId when
                you create a new job. However, this is not recommended, and you must ensure that your devices are not
                using the jobId to refer to the deleted job.
            force: (Optional) When true, you can delete a job which is "IN_PROGRESS". Otherwise, you can only delete a
                job which is in a terminal state ("COMPLETED" or "CANCELED") or an exception will occur. The default is
                false. Deleting a job which is "IN_PROGRESS", will cause a device which is executing the job to be
                unable to access job information or update the job execution status. Use caution and ensure that each
                device executing a job which is deleted is able to recover to a valid state.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException InvalidStateTransitionException
                LimitExceededException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ResourceNotFoundException | InvalidStateTransitionException |
                LimitExceededException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_job(
                job_id, force=force, namespace_id=namespace_id, request_options=request_options
            ),
        )

    async def describe_job(
        self,
        job_id: str,
        *,
        before_substitution: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeJobResponse:
        """Describes a job. Requires permission to access the DescribeJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            before_substitution: Provides a view of the job document before and after the substitution parameters have
                been resolved with their exact values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_job(
                job_id, before_substitution=before_substitution, request_options=request_options
            ),
        )

    async def describe_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeJobExecutionResponse:
        """Describes a job execution. Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_job_execution(
                job_id, thing_name, execution_number=execution_number, request_options=request_options
            ),
        )

    async def get_job_document(
        self,
        job_id: str,
        *,
        before_substitution: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetJobDocumentResponse:
        """Gets a job document. Requires permission to access the GetJobDocument action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            before_substitution: Provides a view of the job document before and after the substitution parameters have
                been resolved with their exact values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_job_document(
                job_id, before_substitution=before_substitution, request_options=request_options
            ),
        )

    async def list_job_executions_for_job(
        self,
        job_id: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForJobResponse:
        """Lists the job executions for a job. Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_executions_for_job(
                job_id, status=status, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_job_executions_for_thing(
        self,
        thing_name: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobExecutionsForThingResponse:
        """Lists the job executions for the specified thing. Requires permission to access the ListJobExecutionsForThing
        action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            job_id: The unique identifier you assigned to this job when it was created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_executions_for_thing(
                thing_name,
                status=status,
                namespace_id=namespace_id,
                max_results=max_results,
                next_token=next_token,
                job_id=job_id,
                request_options=request_options,
            ),
        )

    async def list_jobs(
        self,
        *,
        status: StatusListJobsOrStr | None = None,
        target_selection: TargetSelectionListJobsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        thing_group_name: str | None = None,
        thing_group_id: str | None = None,
        namespace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobsResponse:
        """Lists jobs. Requires permission to access the ListJobs action.

        Args:
            status: An optional filter that lets you search for jobs that have the specified status.
            target_selection: Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all
                those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also be
                run on a thing when a change is detected in a target. For example, a job will run on a thing when the
                thing is added to a target group, even after the job was completed by all things originally in the
                group. We recommend that you use continuous jobs instead of snapshot jobs for dynamic thing group
                targets. By using continuous jobs, devices that join the group receive the job execution even after the
                jo
            max_results: The maximum number of results to return per request.
            next_token: The token to retrieve the next set of results.
            thing_group_name: A filter that limits the returned jobs to those for the specified group.
            thing_group_id: A filter that limits the returned jobs to those for the specified group.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_jobs(
                status=status,
                target_selection=target_selection,
                max_results=max_results,
                next_token=next_token,
                thing_group_name=thing_group_name,
                thing_group_id=thing_group_id,
                namespace_id=namespace_id,
                request_options=request_options,
            ),
        )

    async def start_next_pending_job_execution(
        self,
        thing_name: str,
        *,
        body: ThingsJobsNextRequest | ThingsJobsNextRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartNextPendingJobExecutionResponse:
        """Gets and starts the next pending (status IN_PROGRESS or QUEUED) job execution for a thing. Requires
        permission to access the StartNextPendingJobExecution action.

        Args:
            thing_name: The name of the thing associated with the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException ResourceNotFoundException
                ServiceUnavailableException ThrottlingException ``error`` is ``CertificateValidationException |
                ResourceNotFoundException | DataJobsIotThrottlingException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.start_next_pending_job_execution(
                thing_name, body=body, request_options=request_options
            ),
        )

    async def update_job(
        self,
        job_id: str,
        *,
        namespace_id: str | None = None,
        body: JobsRequestUpdateJob | JobsRequestUpdateJobDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates supported fields of the specified job. Requires permission to access the UpdateJob action.

        Args:
            job_id: The ID of the job to be updated.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_job(
                job_id, namespace_id=namespace_id, body=body, request_options=request_options
            ),
        )

    async def update_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        body: ThingsJobsRequest | ThingsJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateJobExecutionResponse:
        """Updates the status of a job execution. Requires permission to access the UpdateJobExecution action.

        Args:
            job_id: The unique identifier assigned to this job when it was created.
            thing_name: The name of the thing associated with the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException InvalidStateTransitionException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException ``error`` is
                ``CertificateValidationException | ResourceNotFoundException |
                DataJobsIotInvalidStateTransitionException | DataJobsIotThrottlingException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_job_execution(
                job_id, thing_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncJobsWithRawResponse:
        return self._with_raw_response


class JobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_targets_with_job(
        self,
        job_id: str,
        *,
        namespace_id: str | None = None,
        body: JobsTargetsRequest | JobsTargetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateTargetsWithJobResponse, AssociateTargetsWithJobErrorBody]:
        """Associates a group with a continuous job. The following criteria must be met: The job must have been created
        with the targetSelection field set to "CONTINUOUS". The job status must currently be "IN_PROGRESS". The total
        number of targets associated with a job must not exceed 100. Requires permission to access the
        AssociateTargetsWithJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/{jobId}/targets"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[str | None]("namespaceId", namespace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsTargetsRequest | JobsTargetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateTargetsWithJobResponse],
            error_mapper=associate_targets_with_job_error_mapper,
            request_options=request_options,
        )

    def cancel_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        body: JobsCancelRequest | JobsCancelRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelJobResponse, CancelJobErrorBody]:
        """Cancels a job. Requires permission to access the CancelJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            force: (Optional) If true job executions with status "IN_PROGRESS" and "QUEUED" are canceled, otherwise only
                job executions with status "QUEUED" are canceled. The default is false. Canceling a job which is
                "IN_PROGRESS", will cause a device which is executing the job to be unable to update the job execution
                status. Use caution and ensure that each device executing a job which is canceled is able to recover to
                a valid state.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/jobs/{jobId}/cancel"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsCancelRequest | JobsCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelJobResponse],
            error_mapper=cancel_job_error_mapper,
            request_options=request_options,
        )

    def create_job(
        self,
        job_id: str,
        *,
        body: JobsRequest | JobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobResponse, CreateJobErrorBody]:
        """Creates a job. Requires permission to access the CreateJob action.

        Args:
            job_id: A job identifier which must be unique for your account. We recommend using a UUID. Alpha-numeric
                characters, "-" and "_" are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsRequest | JobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateJobResponse],
            error_mapper=create_job_error_mapper,
            request_options=request_options,
        )

    def delete_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteJobErrorBody]:
        """Deletes a job and its related job executions. Deleting a job may take time, depending on the number of job
        executions created for the job and various other factors. While the job is being deleted, the status of the job
        will be shown as "DELETION_IN_PROGRESS". Attempting to delete or cancel a job whose status is already
        "DELETION_IN_PROGRESS" will result in an error. Only 10 jobs may have status "DELETION_IN_PROGRESS" at the same
        time, or a LimitExceededException will occur. Requires permission to access the DeleteJob action.

        Args:
            job_id: The ID of the job to be deleted. After a job deletion is completed, you may reuse this jobId when
                you create a new job. However, this is not recommended, and you must ensure that your devices are not
                using the jobId to refer to the deleted job.
            force: (Optional) When true, you can delete a job which is "IN_PROGRESS". Otherwise, you can only delete a
                job which is in a terminal state ("COMPLETED" or "CANCELED") or an exception will occur. The default is
                false. Deleting a job which is "IN_PROGRESS", will cause a device which is executing the job to be
                unable to access job information or update the job execution status. Use caution and ensure that each
                device executing a job which is deleted is able to recover to a valid state.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("force", force), param[str | None]("namespaceId", namespace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    def describe_job(
        self,
        job_id: str,
        *,
        before_substitution: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobResponse, DescribeJobErrorBody]:
        """Describes a job. Requires permission to access the DescribeJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            before_substitution: Provides a view of the job document before and after the substitution parameters have
                been resolved with their exact values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("beforeSubstitution", before_substitution)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobResponse],
            error_mapper=describe_job_error_mapper,
            request_options=request_options,
        )

    def describe_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobExecutionResponse, DescribeJobExecutionErrorBody]:
        """Describes a job execution. Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            query_params=[param[int | None]("executionNumber", execution_number)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeJobExecutionResponse],
            error_mapper=describe_job_execution_error_mapper,
            request_options=request_options,
        )

    def get_job_document(
        self,
        job_id: str,
        *,
        before_substitution: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetJobDocumentResponse, GetJobDocumentErrorBody]:
        """Gets a job document. Requires permission to access the GetJobDocument action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            before_substitution: Provides a view of the job document before and after the substitution parameters have
                been resolved with their exact values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/job-document"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("beforeSubstitution", before_substitution)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetJobDocumentResponse],
            error_mapper=get_job_document_error_mapper,
            request_options=request_options,
        )

    def list_job_executions_for_job(
        self,
        job_id: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJobErrorBody]:
        """Lists the job executions for a job. Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/things"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[
                param[StatusVariantKeydvkOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobExecutionsForJobResponse],
            error_mapper=list_job_executions_for_job_error_mapper,
            request_options=request_options,
        )

    def list_job_executions_for_thing(
        self,
        thing_name: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThingErrorBody]:
        """Lists the job executions for the specified thing. Requires permission to access the ListJobExecutionsForThing
        action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            job_id: The unique identifier you assigned to this job when it was created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/jobs"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[StatusVariantKeydvkOrStr | None]("status", status),
                param[str | None]("namespaceId", namespace_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("jobId", job_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobExecutionsForThingResponse],
            error_mapper=list_job_executions_for_thing_error_mapper,
            request_options=request_options,
        )

    def list_jobs(
        self,
        *,
        status: StatusListJobsOrStr | None = None,
        target_selection: TargetSelectionListJobsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        thing_group_name: str | None = None,
        thing_group_id: str | None = None,
        namespace_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """Lists jobs. Requires permission to access the ListJobs action.

        Args:
            status: An optional filter that lets you search for jobs that have the specified status.
            target_selection: Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all
                those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also be
                run on a thing when a change is detected in a target. For example, a job will run on a thing when the
                thing is added to a target group, even after the job was completed by all things originally in the
                group. We recommend that you use continuous jobs instead of snapshot jobs for dynamic thing group
                targets. By using continuous jobs, devices that join the group receive the job execution even after the
                jo
            max_results: The maximum number of results to return per request.
            next_token: The token to retrieve the next set of results.
            thing_group_name: A filter that limits the returned jobs to those for the specified group.
            thing_group_id: A filter that limits the returned jobs to those for the specified group.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs"),
            query_params=[
                param[StatusListJobsOrStr | None]("status", status),
                param[TargetSelectionListJobsOrStr | None]("targetSelection", target_selection),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("thingGroupName", thing_group_name),
                param[str | None]("thingGroupId", thing_group_id),
                param[str | None]("namespaceId", namespace_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    def start_next_pending_job_execution(
        self,
        thing_name: str,
        *,
        body: ThingsJobsNextRequest | ThingsJobsNextRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNextPendingJobExecutionResponse, StartNextPendingJobExecutionErrorBody]:
        """Gets and starts the next pending (status IN_PROGRESS or QUEUED) job execution for a thing. Requires
        permission to access the StartNextPendingJobExecution action.

        Args:
            thing_name: The name of the thing associated with the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary_aws_io_t_jobs_api("/things/{thingName}/jobs/$next"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsJobsNextRequest | ThingsJobsNextRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartNextPendingJobExecutionResponse],
            error_mapper=start_next_pending_job_execution_error_mapper,
            request_options=request_options,
        )

    def update_job(
        self,
        job_id: str,
        *,
        namespace_id: str | None = None,
        body: JobsRequestUpdateJob | JobsRequestUpdateJobDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateJobErrorBody]:
        """Updates supported fields of the specified job. Requires permission to access the UpdateJob action.

        Args:
            job_id: The ID of the job to be updated.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[str | None]("namespaceId", namespace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsRequestUpdateJob | JobsRequestUpdateJobDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_job_error_mapper,
            request_options=request_options,
        )

    def update_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        body: ThingsJobsRequest | ThingsJobsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateJobExecutionResponse, UpdateJobExecutionErrorBody]:
        """Updates the status of a job execution. Requires permission to access the UpdateJobExecution action.

        Args:
            job_id: The unique identifier assigned to this job when it was created.
            thing_name: The name of the thing associated with the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_aws_io_t_jobs_api("/things/{thingName}/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsJobsRequest | ThingsJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateJobExecutionResponse],
            error_mapper=update_job_execution_error_mapper,
            request_options=request_options,
        )


class AsyncJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_targets_with_job(
        self,
        job_id: str,
        *,
        namespace_id: str | None = None,
        body: JobsTargetsRequest | JobsTargetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateTargetsWithJobResponse, AssociateTargetsWithJobErrorBody]:
        """Associates a group with a continuous job. The following criteria must be met: The job must have been created
        with the targetSelection field set to "CONTINUOUS". The job status must currently be "IN_PROGRESS". The total
        number of targets associated with a job must not exceed 100. Requires permission to access the
        AssociateTargetsWithJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/jobs/{jobId}/targets"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[str | None]("namespaceId", namespace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsTargetsRequest | JobsTargetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateTargetsWithJobResponse],
            error_mapper=associate_targets_with_job_error_mapper,
            request_options=request_options,
        )

    async def cancel_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        body: JobsCancelRequest | JobsCancelRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CancelJobResponse, CancelJobErrorBody]:
        """Cancels a job. Requires permission to access the CancelJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            force: (Optional) If true job executions with status "IN_PROGRESS" and "QUEUED" are canceled, otherwise only
                job executions with status "QUEUED" are canceled. The default is false. Canceling a job which is
                "IN_PROGRESS", will cause a device which is executing the job to be unable to update the job execution
                status. Use caution and ensure that each device executing a job which is canceled is able to recover to
                a valid state.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/jobs/{jobId}/cancel"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("force", force)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsCancelRequest | JobsCancelRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelJobResponse],
            error_mapper=cancel_job_error_mapper,
            request_options=request_options,
        )

    async def create_job(
        self,
        job_id: str,
        *,
        body: JobsRequest | JobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateJobResponse, CreateJobErrorBody]:
        """Creates a job. Requires permission to access the CreateJob action.

        Args:
            job_id: A job identifier which must be unique for your account. We recommend using a UUID. Alpha-numeric
                characters, "-" and "_" are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsRequest | JobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateJobResponse],
            error_mapper=create_job_error_mapper,
            request_options=request_options,
        )

    async def delete_job(
        self,
        job_id: str,
        *,
        force: bool | None = None,
        namespace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteJobErrorBody]:
        """Deletes a job and its related job executions. Deleting a job may take time, depending on the number of job
        executions created for the job and various other factors. While the job is being deleted, the status of the job
        will be shown as "DELETION_IN_PROGRESS". Attempting to delete or cancel a job whose status is already
        "DELETION_IN_PROGRESS" will result in an error. Only 10 jobs may have status "DELETION_IN_PROGRESS" at the same
        time, or a LimitExceededException will occur. Requires permission to access the DeleteJob action.

        Args:
            job_id: The ID of the job to be deleted. After a job deletion is completed, you may reuse this jobId when
                you create a new job. However, this is not recommended, and you must ensure that your devices are not
                using the jobId to refer to the deleted job.
            force: (Optional) When true, you can delete a job which is "IN_PROGRESS". Otherwise, you can only delete a
                job which is in a terminal state ("COMPLETED" or "CANCELED") or an exception will occur. The default is
                false. Deleting a job which is "IN_PROGRESS", will cause a device which is executing the job to be
                unable to access job information or update the job execution status. Use caution and ensure that each
                device executing a job which is deleted is able to recover to a valid state.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("force", force), param[str | None]("namespaceId", namespace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_job_error_mapper,
            request_options=request_options,
        )

    async def describe_job(
        self,
        job_id: str,
        *,
        before_substitution: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobResponse, DescribeJobErrorBody]:
        """Describes a job. Requires permission to access the DescribeJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            before_substitution: Provides a view of the job document before and after the substitution parameters have
                been resolved with their exact values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("beforeSubstitution", before_substitution)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobResponse],
            error_mapper=describe_job_error_mapper,
            request_options=request_options,
        )

    async def describe_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        execution_number: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeJobExecutionResponse, DescribeJobExecutionErrorBody]:
        """Describes a job execution. Requires permission to access the DescribeJobExecution action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            thing_name: The name of the thing on which the job execution is running.
            execution_number: A string (consisting of the digits "0" through "9" which is used to specify a particular
                job execution on a particular device.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            query_params=[param[int | None]("executionNumber", execution_number)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeJobExecutionResponse],
            error_mapper=describe_job_execution_error_mapper,
            request_options=request_options,
        )

    async def get_job_document(
        self,
        job_id: str,
        *,
        before_substitution: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetJobDocumentResponse, GetJobDocumentErrorBody]:
        """Gets a job document. Requires permission to access the GetJobDocument action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            before_substitution: Provides a view of the job document before and after the substitution parameters have
                been resolved with their exact values.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/job-document"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[bool | None]("beforeSubstitution", before_substitution)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetJobDocumentResponse],
            error_mapper=get_job_document_error_mapper,
            request_options=request_options,
        )

    async def list_job_executions_for_job(
        self,
        job_id: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForJobResponse, ListJobExecutionsForJobErrorBody]:
        """Lists the job executions for a job. Requires permission to access the ListJobExecutionsForJob action.

        Args:
            job_id: The unique identifier you assigned to this job when it was created.
            status: The status of the job.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs/{jobId}/things"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[
                param[StatusVariantKeydvkOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobExecutionsForJobResponse],
            error_mapper=list_job_executions_for_job_error_mapper,
            request_options=request_options,
        )

    async def list_job_executions_for_thing(
        self,
        thing_name: str,
        *,
        status: StatusVariantKeydvkOrStr | None = None,
        namespace_id: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        job_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobExecutionsForThingResponse, ListJobExecutionsForThingErrorBody]:
        """Lists the job executions for the specified thing. Requires permission to access the ListJobExecutionsForThing
        action.

        Args:
            thing_name: The thing name.
            status: An optional filter that lets you search for jobs that have the specified status.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            max_results: The maximum number of results to be returned per request.
            next_token: The token to retrieve the next set of results.
            job_id: The unique identifier you assigned to this job when it was created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/jobs"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[
                param[StatusVariantKeydvkOrStr | None]("status", status),
                param[str | None]("namespaceId", namespace_id),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("jobId", job_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobExecutionsForThingResponse],
            error_mapper=list_job_executions_for_thing_error_mapper,
            request_options=request_options,
        )

    async def list_jobs(
        self,
        *,
        status: StatusListJobsOrStr | None = None,
        target_selection: TargetSelectionListJobsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        thing_group_name: str | None = None,
        thing_group_id: str | None = None,
        namespace_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobsResponse, ListJobsErrorBody]:
        """Lists jobs. Requires permission to access the ListJobs action.

        Args:
            status: An optional filter that lets you search for jobs that have the specified status.
            target_selection: Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all
                those things specified as targets have completed the job (SNAPSHOT). If continuous, the job may also be
                run on a thing when a change is detected in a target. For example, a job will run on a thing when the
                thing is added to a target group, even after the job was completed by all things originally in the
                group. We recommend that you use continuous jobs instead of snapshot jobs for dynamic thing group
                targets. By using continuous jobs, devices that join the group receive the job execution even after the
                jo
            max_results: The maximum number of results to return per request.
            next_token: The token to retrieve the next set of results.
            thing_group_name: A filter that limits the returned jobs to those for the specified group.
            thing_group_id: A filter that limits the returned jobs to those for the specified group.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/jobs"),
            query_params=[
                param[StatusListJobsOrStr | None]("status", status),
                param[TargetSelectionListJobsOrStr | None]("targetSelection", target_selection),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("thingGroupName", thing_group_name),
                param[str | None]("thingGroupId", thing_group_id),
                param[str | None]("namespaceId", namespace_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobsResponse],
            error_mapper=list_jobs_error_mapper,
            request_options=request_options,
        )

    async def start_next_pending_job_execution(
        self,
        thing_name: str,
        *,
        body: ThingsJobsNextRequest | ThingsJobsNextRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartNextPendingJobExecutionResponse, StartNextPendingJobExecutionErrorBody]:
        """Gets and starts the next pending (status IN_PROGRESS or QUEUED) job execution for a thing. Requires
        permission to access the StartNextPendingJobExecution action.

        Args:
            thing_name: The name of the thing associated with the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary_aws_io_t_jobs_api("/things/{thingName}/jobs/$next"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsJobsNextRequest | ThingsJobsNextRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartNextPendingJobExecutionResponse],
            error_mapper=start_next_pending_job_execution_error_mapper,
            request_options=request_options,
        )

    async def update_job(
        self,
        job_id: str,
        *,
        namespace_id: str | None = None,
        body: JobsRequestUpdateJob | JobsRequestUpdateJobDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateJobErrorBody]:
        """Updates supported fields of the specified job. Requires permission to access the UpdateJob action.

        Args:
            job_id: The ID of the job to be updated.
            namespace_id: The namespace used to indicate that a job is a customer-managed job. When you specify a value
                for this parameter, Amazon Web Services IoT Core sends jobs notifications to MQTT topics that contain
                the value in the following format. $aws/things/THING_NAME/jobs/JOB_ID/notify-namespace-NAMESPACE_ID/ The
                namespaceId feature is only supported by IoT Greengrass at this time. For more information, see Setting
                up IoT Greengrass core devices.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id)],
            query_params=[param[str | None]("namespaceId", namespace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[JobsRequestUpdateJob | JobsRequestUpdateJobDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_job_error_mapper,
            request_options=request_options,
        )

    async def update_job_execution(
        self,
        job_id: str,
        thing_name: str,
        *,
        body: ThingsJobsRequest | ThingsJobsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateJobExecutionResponse, UpdateJobExecutionErrorBody]:
        """Updates the status of a job execution. Requires permission to access the UpdateJobExecution action.

        Args:
            job_id: The unique identifier assigned to this job when it was created.
            thing_name: The name of the thing associated with the device.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary_aws_io_t_jobs_api("/things/{thingName}/jobs/{jobId}"),
            path_params=[param[str]("jobId", job_id), param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingsJobsRequest | ThingsJobsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateJobExecutionResponse],
            error_mapper=update_job_execution_error_mapper,
            request_options=request_options,
        )
