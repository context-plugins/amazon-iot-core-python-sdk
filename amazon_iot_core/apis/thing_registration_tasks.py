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
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.describe_thing_registration_task_error import (
    DescribeThingRegistrationTaskErrorBody,
    describe_thing_registration_task_error_mapper,
)
from ..errors.list_thing_registration_task_reports_error import (
    ListThingRegistrationTaskReportsErrorBody,
    list_thing_registration_task_reports_error_mapper,
)
from ..errors.list_thing_registration_tasks_error import (
    ListThingRegistrationTasksErrorBody,
    list_thing_registration_tasks_error_mapper,
)
from ..errors.start_thing_registration_task_error import (
    StartThingRegistrationTaskErrorBody,
    start_thing_registration_task_error_mapper,
)
from ..errors.stop_thing_registration_task_error import (
    StopThingRegistrationTaskErrorBody,
    stop_thing_registration_task_error_mapper,
)
from ..models.describe_thing_registration_task_response import DescribeThingRegistrationTaskResponse
from ..models.enums.report_type_list_thing_registration_task_reports import (
    ReportTypeListThingRegistrationTaskReportsOrStr,
)
from ..models.enums.status_list_thing_registration_tasks import StatusListThingRegistrationTasksOrStr
from ..models.list_thing_registration_task_reports_response import ListThingRegistrationTaskReportsResponse
from ..models.list_thing_registration_tasks_response import ListThingRegistrationTasksResponse
from ..models.start_thing_registration_task_response import StartThingRegistrationTaskResponse
from ..models.thing_registration_tasks_request import ThingRegistrationTasksRequest, ThingRegistrationTasksRequestDict
from ..server.server import Server


class ThingRegistrationTasks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ThingRegistrationTasksWithRawResponse(client, server, auth)

    def describe_thing_registration_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeThingRegistrationTaskResponse:
        """Describes a bulk thing provisioning task. Requires permission to access the DescribeThingRegistrationTask
        action.

        Args:
            task_id: The task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_thing_registration_task(task_id, request_options=request_options)
        )

    def list_thing_registration_task_reports(
        self,
        task_id: str,
        report_type: ReportTypeListThingRegistrationTaskReportsOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingRegistrationTaskReportsResponse:
        """Information about the thing registration tasks.

        Args:
            task_id: The id of the task.
            report_type: The type of task report.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_thing_registration_task_reports(
                task_id, report_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_thing_registration_tasks(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListThingRegistrationTasksOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingRegistrationTasksResponse:
        """List bulk thing provisioning tasks. Requires permission to access the ListThingRegistrationTasks action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            status: The status of the bulk thing provisioning task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_thing_registration_tasks(
                next_token=next_token, max_results=max_results, status=status, request_options=request_options
            ),
        )

    def start_thing_registration_task(
        self,
        *,
        body: ThingRegistrationTasksRequest | ThingRegistrationTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartThingRegistrationTaskResponse:
        """Creates a bulk thing provisioning task. Requires permission to access the StartThingRegistrationTask action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.start_thing_registration_task(body=body, request_options=request_options))

    def stop_thing_registration_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels a bulk thing provisioning task. Requires permission to access the StopThingRegistrationTask action.

        Args:
            task_id: The bulk thing provisioning task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.stop_thing_registration_task(task_id, request_options=request_options))

    @property
    def with_raw_response(self) -> ThingRegistrationTasksWithRawResponse:
        return self._with_raw_response


class AsyncThingRegistrationTasks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncThingRegistrationTasksWithRawResponse(client, server, auth)

    async def describe_thing_registration_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeThingRegistrationTaskResponse:
        """Describes a bulk thing provisioning task. Requires permission to access the DescribeThingRegistrationTask
        action.

        Args:
            task_id: The task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_thing_registration_task(task_id, request_options=request_options)
        )

    async def list_thing_registration_task_reports(
        self,
        task_id: str,
        report_type: ReportTypeListThingRegistrationTaskReportsOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingRegistrationTaskReportsResponse:
        """Information about the thing registration tasks.

        Args:
            task_id: The id of the task.
            report_type: The type of task report.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_thing_registration_task_reports(
                task_id, report_type, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_thing_registration_tasks(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListThingRegistrationTasksOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingRegistrationTasksResponse:
        """List bulk thing provisioning tasks. Requires permission to access the ListThingRegistrationTasks action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            status: The status of the bulk thing provisioning task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_thing_registration_tasks(
                next_token=next_token, max_results=max_results, status=status, request_options=request_options
            ),
        )

    async def start_thing_registration_task(
        self,
        *,
        body: ThingRegistrationTasksRequest | ThingRegistrationTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartThingRegistrationTaskResponse:
        """Creates a bulk thing provisioning task. Requires permission to access the StartThingRegistrationTask action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.start_thing_registration_task(body=body, request_options=request_options)
        )

    async def stop_thing_registration_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels a bulk thing provisioning task. Requires permission to access the StopThingRegistrationTask action.

        Args:
            task_id: The bulk thing provisioning task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_thing_registration_task(task_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncThingRegistrationTasksWithRawResponse:
        return self._with_raw_response


class ThingRegistrationTasksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_thing_registration_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeThingRegistrationTaskResponse, DescribeThingRegistrationTaskErrorBody]:
        """Describes a bulk thing provisioning task. Requires permission to access the DescribeThingRegistrationTask
        action.

        Args:
            task_id: The task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-registration-tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeThingRegistrationTaskResponse],
            error_mapper=describe_thing_registration_task_error_mapper,
            request_options=request_options,
        )

    def list_thing_registration_task_reports(
        self,
        task_id: str,
        report_type: ReportTypeListThingRegistrationTaskReportsOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingRegistrationTaskReportsResponse, ListThingRegistrationTaskReportsErrorBody]:
        """Information about the thing registration tasks.

        Args:
            task_id: The id of the task.
            report_type: The type of task report.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-registration-tasks/{taskId}/reports"),
            path_params=[param[str]("taskId", task_id)],
            query_params=[
                param[ReportTypeListThingRegistrationTaskReportsOrStr]("reportType", report_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingRegistrationTaskReportsResponse],
            error_mapper=list_thing_registration_task_reports_error_mapper,
            request_options=request_options,
        )

    def list_thing_registration_tasks(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListThingRegistrationTasksOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingRegistrationTasksResponse, ListThingRegistrationTasksErrorBody]:
        """List bulk thing provisioning tasks. Requires permission to access the ListThingRegistrationTasks action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            status: The status of the bulk thing provisioning task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-registration-tasks"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[StatusListThingRegistrationTasksOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingRegistrationTasksResponse],
            error_mapper=list_thing_registration_tasks_error_mapper,
            request_options=request_options,
        )

    def start_thing_registration_task(
        self,
        *,
        body: ThingRegistrationTasksRequest | ThingRegistrationTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartThingRegistrationTaskResponse, StartThingRegistrationTaskErrorBody]:
        """Creates a bulk thing provisioning task. Requires permission to access the StartThingRegistrationTask action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/thing-registration-tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingRegistrationTasksRequest | ThingRegistrationTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartThingRegistrationTaskResponse],
            error_mapper=start_thing_registration_task_error_mapper,
            request_options=request_options,
        )

    def stop_thing_registration_task(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopThingRegistrationTaskErrorBody]:
        """Cancels a bulk thing provisioning task. Requires permission to access the StopThingRegistrationTask action.

        Args:
            task_id: The bulk thing provisioning task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/thing-registration-tasks/{taskId}/cancel"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_thing_registration_task_error_mapper,
            request_options=request_options,
        )


class AsyncThingRegistrationTasksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_thing_registration_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeThingRegistrationTaskResponse, DescribeThingRegistrationTaskErrorBody]:
        """Describes a bulk thing provisioning task. Requires permission to access the DescribeThingRegistrationTask
        action.

        Args:
            task_id: The task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-registration-tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeThingRegistrationTaskResponse],
            error_mapper=describe_thing_registration_task_error_mapper,
            request_options=request_options,
        )

    async def list_thing_registration_task_reports(
        self,
        task_id: str,
        report_type: ReportTypeListThingRegistrationTaskReportsOrStr,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingRegistrationTaskReportsResponse, ListThingRegistrationTaskReportsErrorBody]:
        """Information about the thing registration tasks.

        Args:
            task_id: The id of the task.
            report_type: The type of task report.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-registration-tasks/{taskId}/reports"),
            path_params=[param[str]("taskId", task_id)],
            query_params=[
                param[ReportTypeListThingRegistrationTaskReportsOrStr]("reportType", report_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingRegistrationTaskReportsResponse],
            error_mapper=list_thing_registration_task_reports_error_mapper,
            request_options=request_options,
        )

    async def list_thing_registration_tasks(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListThingRegistrationTasksOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingRegistrationTasksResponse, ListThingRegistrationTasksErrorBody]:
        """List bulk thing provisioning tasks. Requires permission to access the ListThingRegistrationTasks action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            status: The status of the bulk thing provisioning task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-registration-tasks"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[StatusListThingRegistrationTasksOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingRegistrationTasksResponse],
            error_mapper=list_thing_registration_tasks_error_mapper,
            request_options=request_options,
        )

    async def start_thing_registration_task(
        self,
        *,
        body: ThingRegistrationTasksRequest | ThingRegistrationTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartThingRegistrationTaskResponse, StartThingRegistrationTaskErrorBody]:
        """Creates a bulk thing provisioning task. Requires permission to access the StartThingRegistrationTask action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/thing-registration-tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingRegistrationTasksRequest | ThingRegistrationTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartThingRegistrationTaskResponse],
            error_mapper=start_thing_registration_task_error_mapper,
            request_options=request_options,
        )

    async def stop_thing_registration_task(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopThingRegistrationTaskErrorBody]:
        """Cancels a bulk thing provisioning task. Requires permission to access the StopThingRegistrationTask action.

        Args:
            task_id: The bulk thing provisioning task ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/thing-registration-tasks/{taskId}/cancel"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_thing_registration_task_error_mapper,
            request_options=request_options,
        )
