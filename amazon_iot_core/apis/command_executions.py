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
from ..errors.delete_command_execution_error import (
    DeleteCommandExecutionErrorBody,
    delete_command_execution_error_mapper,
)
from ..errors.get_command_execution_error import GetCommandExecutionErrorBody, get_command_execution_error_mapper
from ..errors.list_command_executions_error import ListCommandExecutionsErrorBody, list_command_executions_error_mapper
from ..models.command_executions_request import CommandExecutionsRequest, CommandExecutionsRequestDict
from ..models.get_command_execution_response import GetCommandExecutionResponse
from ..models.list_command_executions_response import ListCommandExecutionsResponse
from ..server.server import Server


class CommandExecutions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CommandExecutionsWithRawResponse(client, server, auth)

    def delete_command_execution(
        self, execution_id: str, target_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete a command execution. Only command executions that enter a terminal state can be deleted from your
        account.

        Args:
            execution_id: The unique identifier of the command execution that you want to delete from your account.
            target_arn: The Amazon Resource Number (ARN) of the target device for which you want to delete command
                executions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_command_execution(execution_id, target_arn, request_options=request_options)
        )

    def get_command_execution(
        self,
        execution_id: str,
        target_arn: str,
        *,
        include_result: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCommandExecutionResponse:
        """Gets information about the specific command execution on a single device.

        Args:
            execution_id: The unique identifier for the command execution. This information is returned as a response of
                the StartCommandExecution API request.
            target_arn: The Amazon Resource Number (ARN) of the device on which the command execution is being
                performed.
            include_result: Can be used to specify whether to include the result of the command execution in the
                GetCommandExecution API response. Your device can use this field to provide additional information about
                the command execution. You only need to specify this field when using the AWS-IoT namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_command_execution(
                execution_id, target_arn, include_result=include_result, request_options=request_options
            ),
        )

    def list_command_executions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: CommandExecutionsRequest | CommandExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCommandExecutionsResponse:
        """List all command executions. You must provide only the startedTimeFilter or the completedTimeFilter
        information. If you provide both time filters, the API will generate an error. You can use this information to
        retrieve a list of command executions within a specific timeframe. You must provide only the commandArn or the
        thingArn information depending on whether you want to list executions for a specific command or an IoT thing. If
        you provide both fields, the API will generate an error. For more information about considerations for using
        this API, see List command executions in your account (CLI).

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_command_executions(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CommandExecutionsWithRawResponse:
        return self._with_raw_response


class AsyncCommandExecutions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCommandExecutionsWithRawResponse(client, server, auth)

    async def delete_command_execution(
        self, execution_id: str, target_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete a command execution. Only command executions that enter a terminal state can be deleted from your
        account.

        Args:
            execution_id: The unique identifier of the command execution that you want to delete from your account.
            target_arn: The Amazon Resource Number (ARN) of the target device for which you want to delete command
                executions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_command_execution(
                execution_id, target_arn, request_options=request_options
            ),
        )

    async def get_command_execution(
        self,
        execution_id: str,
        target_arn: str,
        *,
        include_result: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCommandExecutionResponse:
        """Gets information about the specific command execution on a single device.

        Args:
            execution_id: The unique identifier for the command execution. This information is returned as a response of
                the StartCommandExecution API request.
            target_arn: The Amazon Resource Number (ARN) of the device on which the command execution is being
                performed.
            include_result: Can be used to specify whether to include the result of the command execution in the
                GetCommandExecution API response. Your device can use this field to provide additional information about
                the command execution. You only need to specify this field when using the AWS-IoT namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_command_execution(
                execution_id, target_arn, include_result=include_result, request_options=request_options
            ),
        )

    async def list_command_executions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: CommandExecutionsRequest | CommandExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCommandExecutionsResponse:
        """List all command executions. You must provide only the startedTimeFilter or the completedTimeFilter
        information. If you provide both time filters, the API will generate an error. You can use this information to
        retrieve a list of command executions within a specific timeframe. You must provide only the commandArn or the
        thingArn information depending on whether you want to list executions for a specific command or an IoT thing. If
        you provide both fields, the API will generate an error. For more information about considerations for using
        this API, see List command executions in your account (CLI).

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_command_executions(
                max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCommandExecutionsWithRawResponse:
        return self._with_raw_response


class CommandExecutionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_command_execution(
        self, execution_id: str, target_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCommandExecutionErrorBody]:
        """Delete a command execution. Only command executions that enter a terminal state can be deleted from your
        account.

        Args:
            execution_id: The unique identifier of the command execution that you want to delete from your account.
            target_arn: The Amazon Resource Number (ARN) of the target device for which you want to delete command
                executions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/command-executions/{executionId}"),
            path_params=[param[str]("executionId", execution_id)],
            query_params=[param[str]("targetArn", target_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_command_execution_error_mapper,
            request_options=request_options,
        )

    def get_command_execution(
        self,
        execution_id: str,
        target_arn: str,
        *,
        include_result: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCommandExecutionResponse, GetCommandExecutionErrorBody]:
        """Gets information about the specific command execution on a single device.

        Args:
            execution_id: The unique identifier for the command execution. This information is returned as a response of
                the StartCommandExecution API request.
            target_arn: The Amazon Resource Number (ARN) of the device on which the command execution is being
                performed.
            include_result: Can be used to specify whether to include the result of the command execution in the
                GetCommandExecution API response. Your device can use this field to provide additional information about
                the command execution. You only need to specify this field when using the AWS-IoT namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/command-executions/{executionId}"),
            path_params=[param[str]("executionId", execution_id)],
            query_params=[param[str]("targetArn", target_arn), param[bool | None]("includeResult", include_result)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCommandExecutionResponse],
            error_mapper=get_command_execution_error_mapper,
            request_options=request_options,
        )

    def list_command_executions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: CommandExecutionsRequest | CommandExecutionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCommandExecutionsResponse, ListCommandExecutionsErrorBody]:
        """List all command executions. You must provide only the startedTimeFilter or the completedTimeFilter
        information. If you provide both time filters, the API will generate an error. You can use this information to
        retrieve a list of command executions within a specific timeframe. You must provide only the commandArn or the
        thingArn information depending on whether you want to list executions for a specific command or an IoT thing. If
        you provide both fields, the API will generate an error. For more information about considerations for using
        this API, see List command executions in your account (CLI).

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/command-executions"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommandExecutionsRequest | CommandExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCommandExecutionsResponse],
            error_mapper=list_command_executions_error_mapper,
            request_options=request_options,
        )


class AsyncCommandExecutionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_command_execution(
        self, execution_id: str, target_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCommandExecutionErrorBody]:
        """Delete a command execution. Only command executions that enter a terminal state can be deleted from your
        account.

        Args:
            execution_id: The unique identifier of the command execution that you want to delete from your account.
            target_arn: The Amazon Resource Number (ARN) of the target device for which you want to delete command
                executions.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/command-executions/{executionId}"),
            path_params=[param[str]("executionId", execution_id)],
            query_params=[param[str]("targetArn", target_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_command_execution_error_mapper,
            request_options=request_options,
        )

    async def get_command_execution(
        self,
        execution_id: str,
        target_arn: str,
        *,
        include_result: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCommandExecutionResponse, GetCommandExecutionErrorBody]:
        """Gets information about the specific command execution on a single device.

        Args:
            execution_id: The unique identifier for the command execution. This information is returned as a response of
                the StartCommandExecution API request.
            target_arn: The Amazon Resource Number (ARN) of the device on which the command execution is being
                performed.
            include_result: Can be used to specify whether to include the result of the command execution in the
                GetCommandExecution API response. Your device can use this field to provide additional information about
                the command execution. You only need to specify this field when using the AWS-IoT namespace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/command-executions/{executionId}"),
            path_params=[param[str]("executionId", execution_id)],
            query_params=[param[str]("targetArn", target_arn), param[bool | None]("includeResult", include_result)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCommandExecutionResponse],
            error_mapper=get_command_execution_error_mapper,
            request_options=request_options,
        )

    async def list_command_executions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: CommandExecutionsRequest | CommandExecutionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCommandExecutionsResponse, ListCommandExecutionsErrorBody]:
        """List all command executions. You must provide only the startedTimeFilter or the completedTimeFilter
        information. If you provide both time filters, the API will generate an error. You can use this information to
        retrieve a list of command executions within a specific timeframe. You must provide only the commandArn or the
        thingArn information depending on whether you want to list executions for a specific command or an IoT thing. If
        you provide both fields, the API will generate an error. For more information about considerations for using
        this API, see List command executions in your account (CLI).

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/command-executions"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommandExecutionsRequest | CommandExecutionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCommandExecutionsResponse],
            error_mapper=list_command_executions_error_mapper,
            request_options=request_options,
        )
