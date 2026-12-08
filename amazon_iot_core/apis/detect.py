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
from ..errors.cancel_detect_mitigation_actions_task_error import (
    CancelDetectMitigationActionsTaskErrorBody,
    cancel_detect_mitigation_actions_task_error_mapper,
)
from ..errors.describe_detect_mitigation_actions_task_error import (
    DescribeDetectMitigationActionsTaskErrorBody,
    describe_detect_mitigation_actions_task_error_mapper,
)
from ..errors.list_detect_mitigation_actions_executions_error import (
    ListDetectMitigationActionsExecutionsErrorBody,
    list_detect_mitigation_actions_executions_error_mapper,
)
from ..errors.list_detect_mitigation_actions_tasks_error import (
    ListDetectMitigationActionsTasksErrorBody,
    list_detect_mitigation_actions_tasks_error_mapper,
)
from ..errors.start_detect_mitigation_actions_task_error import (
    StartDetectMitigationActionsTaskErrorBody,
    start_detect_mitigation_actions_task_error_mapper,
)
from ..models.describe_detect_mitigation_actions_task_response import DescribeDetectMitigationActionsTaskResponse
from ..models.detect_mitigationactions_tasks_request import (
    DetectMitigationactionsTasksRequest,
    DetectMitigationactionsTasksRequestDict,
)
from ..models.list_detect_mitigation_actions_executions_response import ListDetectMitigationActionsExecutionsResponse
from ..models.list_detect_mitigation_actions_tasks_response import ListDetectMitigationActionsTasksResponse
from ..models.start_detect_mitigation_actions_task_response import StartDetectMitigationActionsTaskResponse
from ..server.server import Server


class Detect:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DetectWithRawResponse(client, server, auth)

    def cancel_detect_mitigation_actions_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Cancels a Device
        Defender ML Detect mitigation action. Requires permission to access the CancelDetectMitigationActionsTask
        action.

        Args:
            task_id: The unique identifier of the task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.cancel_detect_mitigation_actions_task(task_id, request_options=request_options)
        )

    def describe_detect_mitigation_actions_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDetectMitigationActionsTaskResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender ML Detect mitigation action. Requires permission to access the
        DescribeDetectMitigationActionsTask action.

        Args:
            task_id: The unique identifier of the task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_detect_mitigation_actions_task(task_id, request_options=request_options)
        )

    def list_detect_mitigation_actions_executions(
        self,
        *,
        task_id: str | None = None,
        violation_id: str | None = None,
        thing_name: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDetectMitigationActionsExecutionsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists mitigation actions
        executions for a Device Defender ML Detect Security Profile. Requires permission to access the
        ListDetectMitigationActionsExecutions action.

        Args:
            task_id: The unique identifier of the task.
            violation_id: The unique identifier of the violation.
            thing_name: The name of the thing whose mitigation actions are listed.
            start_time: A filter to limit results to those found after the specified time. You must specify either the
                startTime and endTime or the taskId, but not both.
            end_time: The end of the time period for which ML Detect mitigation actions executions are returned.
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
            self._with_raw_response.list_detect_mitigation_actions_executions(
                task_id=task_id,
                violation_id=violation_id,
                thing_name=thing_name,
                start_time=start_time,
                end_time=end_time,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_detect_mitigation_actions_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDetectMitigationActionsTasksResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. List of Device Defender
        ML Detect mitigation actions tasks. Requires permission to access the ListDetectMitigationActionsTasks action.

        Args:
            start_time: A filter to limit results to those found after the specified time. You must specify either the
                startTime and endTime or the taskId, but not both.
            end_time: The end of the time period for which ML Detect mitigation actions tasks are returned.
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
            self._with_raw_response.list_detect_mitigation_actions_tasks(
                start_time, end_time, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def start_detect_mitigation_actions_task(
        self,
        task_id: str,
        *,
        body: DetectMitigationactionsTasksRequest | DetectMitigationactionsTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartDetectMitigationActionsTaskResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Starts a Device Defender
        ML Detect mitigation actions task. Requires permission to access the StartDetectMitigationActionsTask action.

        Args:
            task_id: The unique identifier of the task.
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
            self._with_raw_response.start_detect_mitigation_actions_task(
                task_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DetectWithRawResponse:
        return self._with_raw_response


class AsyncDetect:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDetectWithRawResponse(client, server, auth)

    async def cancel_detect_mitigation_actions_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Cancels a Device
        Defender ML Detect mitigation action. Requires permission to access the CancelDetectMitigationActionsTask
        action.

        Args:
            task_id: The unique identifier of the task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_detect_mitigation_actions_task(
                task_id, request_options=request_options
            ),
        )

    async def describe_detect_mitigation_actions_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDetectMitigationActionsTaskResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender ML Detect mitigation action. Requires permission to access the
        DescribeDetectMitigationActionsTask action.

        Args:
            task_id: The unique identifier of the task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_detect_mitigation_actions_task(
                task_id, request_options=request_options
            ),
        )

    async def list_detect_mitigation_actions_executions(
        self,
        *,
        task_id: str | None = None,
        violation_id: str | None = None,
        thing_name: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDetectMitigationActionsExecutionsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists mitigation actions
        executions for a Device Defender ML Detect Security Profile. Requires permission to access the
        ListDetectMitigationActionsExecutions action.

        Args:
            task_id: The unique identifier of the task.
            violation_id: The unique identifier of the violation.
            thing_name: The name of the thing whose mitigation actions are listed.
            start_time: A filter to limit results to those found after the specified time. You must specify either the
                startTime and endTime or the taskId, but not both.
            end_time: The end of the time period for which ML Detect mitigation actions executions are returned.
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
            await self._with_raw_response.list_detect_mitigation_actions_executions(
                task_id=task_id,
                violation_id=violation_id,
                thing_name=thing_name,
                start_time=start_time,
                end_time=end_time,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_detect_mitigation_actions_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDetectMitigationActionsTasksResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. List of Device Defender
        ML Detect mitigation actions tasks. Requires permission to access the ListDetectMitigationActionsTasks action.

        Args:
            start_time: A filter to limit results to those found after the specified time. You must specify either the
                startTime and endTime or the taskId, but not both.
            end_time: The end of the time period for which ML Detect mitigation actions tasks are returned.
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
            await self._with_raw_response.list_detect_mitigation_actions_tasks(
                start_time, end_time, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def start_detect_mitigation_actions_task(
        self,
        task_id: str,
        *,
        body: DetectMitigationactionsTasksRequest | DetectMitigationactionsTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartDetectMitigationActionsTaskResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Starts a Device Defender
        ML Detect mitigation actions task. Requires permission to access the StartDetectMitigationActionsTask action.

        Args:
            task_id: The unique identifier of the task.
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
            await self._with_raw_response.start_detect_mitigation_actions_task(
                task_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDetectWithRawResponse:
        return self._with_raw_response


class DetectWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_detect_mitigation_actions_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelDetectMitigationActionsTaskErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Cancels a Device
        Defender ML Detect mitigation action. Requires permission to access the CancelDetectMitigationActionsTask
        action.

        Args:
            task_id: The unique identifier of the task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/detect/mitigationactions/tasks/{taskId}/cancel"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_detect_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    def describe_detect_mitigation_actions_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDetectMitigationActionsTaskResponse, DescribeDetectMitigationActionsTaskErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender ML Detect mitigation action. Requires permission to access the
        DescribeDetectMitigationActionsTask action.

        Args:
            task_id: The unique identifier of the task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detect/mitigationactions/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDetectMitigationActionsTaskResponse],
            error_mapper=describe_detect_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    def list_detect_mitigation_actions_executions(
        self,
        *,
        task_id: str | None = None,
        violation_id: str | None = None,
        thing_name: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDetectMitigationActionsExecutionsResponse, ListDetectMitigationActionsExecutionsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists mitigation actions
        executions for a Device Defender ML Detect Security Profile. Requires permission to access the
        ListDetectMitigationActionsExecutions action.

        Args:
            task_id: The unique identifier of the task.
            violation_id: The unique identifier of the violation.
            thing_name: The name of the thing whose mitigation actions are listed.
            start_time: A filter to limit results to those found after the specified time. You must specify either the
                startTime and endTime or the taskId, but not both.
            end_time: The end of the time period for which ML Detect mitigation actions executions are returned.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detect/mitigationactions/executions"),
            query_params=[
                param[str | None]("taskId", task_id),
                param[str | None]("violationId", violation_id),
                param[str | None]("thingName", thing_name),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDetectMitigationActionsExecutionsResponse],
            error_mapper=list_detect_mitigation_actions_executions_error_mapper,
            request_options=request_options,
        )

    def list_detect_mitigation_actions_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDetectMitigationActionsTasksResponse, ListDetectMitigationActionsTasksErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. List of Device Defender
        ML Detect mitigation actions tasks. Requires permission to access the ListDetectMitigationActionsTasks action.

        Args:
            start_time: A filter to limit results to those found after the specified time. You must specify either the
                startTime and endTime or the taskId, but not both.
            end_time: The end of the time period for which ML Detect mitigation actions tasks are returned.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detect/mitigationactions/tasks"),
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDetectMitigationActionsTasksResponse],
            error_mapper=list_detect_mitigation_actions_tasks_error_mapper,
            request_options=request_options,
        )

    def start_detect_mitigation_actions_task(
        self,
        task_id: str,
        *,
        body: DetectMitigationactionsTasksRequest | DetectMitigationactionsTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDetectMitigationActionsTaskResponse, StartDetectMitigationActionsTaskErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Starts a Device Defender
        ML Detect mitigation actions task. Requires permission to access the StartDetectMitigationActionsTask action.

        Args:
            task_id: The unique identifier of the task.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/detect/mitigationactions/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectMitigationactionsTasksRequest | DetectMitigationactionsTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartDetectMitigationActionsTaskResponse],
            error_mapper=start_detect_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )


class AsyncDetectWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_detect_mitigation_actions_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelDetectMitigationActionsTaskErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Cancels a Device
        Defender ML Detect mitigation action. Requires permission to access the CancelDetectMitigationActionsTask
        action.

        Args:
            task_id: The unique identifier of the task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/detect/mitigationactions/tasks/{taskId}/cancel"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_detect_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    async def describe_detect_mitigation_actions_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDetectMitigationActionsTaskResponse, DescribeDetectMitigationActionsTaskErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender ML Detect mitigation action. Requires permission to access the
        DescribeDetectMitigationActionsTask action.

        Args:
            task_id: The unique identifier of the task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detect/mitigationactions/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDetectMitigationActionsTaskResponse],
            error_mapper=describe_detect_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )

    async def list_detect_mitigation_actions_executions(
        self,
        *,
        task_id: str | None = None,
        violation_id: str | None = None,
        thing_name: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDetectMitigationActionsExecutionsResponse, ListDetectMitigationActionsExecutionsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists mitigation actions
        executions for a Device Defender ML Detect Security Profile. Requires permission to access the
        ListDetectMitigationActionsExecutions action.

        Args:
            task_id: The unique identifier of the task.
            violation_id: The unique identifier of the violation.
            thing_name: The name of the thing whose mitigation actions are listed.
            start_time: A filter to limit results to those found after the specified time. You must specify either the
                startTime and endTime or the taskId, but not both.
            end_time: The end of the time period for which ML Detect mitigation actions executions are returned.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detect/mitigationactions/executions"),
            query_params=[
                param[str | None]("taskId", task_id),
                param[str | None]("violationId", violation_id),
                param[str | None]("thingName", thing_name),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDetectMitigationActionsExecutionsResponse],
            error_mapper=list_detect_mitigation_actions_executions_error_mapper,
            request_options=request_options,
        )

    async def list_detect_mitigation_actions_tasks(
        self,
        start_time: RFC3339DateTime,
        end_time: RFC3339DateTime,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDetectMitigationActionsTasksResponse, ListDetectMitigationActionsTasksErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. List of Device Defender
        ML Detect mitigation actions tasks. Requires permission to access the ListDetectMitigationActionsTasks action.

        Args:
            start_time: A filter to limit results to those found after the specified time. You must specify either the
                startTime and endTime or the taskId, but not both.
            end_time: The end of the time period for which ML Detect mitigation actions tasks are returned.
            max_results: The maximum number of results to return at one time. The default is 25.
            next_token: The token for the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/detect/mitigationactions/tasks"),
            query_params=[
                param[RFC3339DateTime]("startTime", start_time),
                param[RFC3339DateTime]("endTime", end_time),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDetectMitigationActionsTasksResponse],
            error_mapper=list_detect_mitigation_actions_tasks_error_mapper,
            request_options=request_options,
        )

    async def start_detect_mitigation_actions_task(
        self,
        task_id: str,
        *,
        body: DetectMitigationactionsTasksRequest | DetectMitigationactionsTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDetectMitigationActionsTaskResponse, StartDetectMitigationActionsTaskErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Starts a Device Defender
        ML Detect mitigation actions task. Requires permission to access the StartDetectMitigationActionsTask action.

        Args:
            task_id: The unique identifier of the task.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/detect/mitigationactions/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DetectMitigationactionsTasksRequest | DetectMitigationactionsTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartDetectMitigationActionsTaskResponse],
            error_mapper=start_detect_mitigation_actions_task_error_mapper,
            request_options=request_options,
        )
