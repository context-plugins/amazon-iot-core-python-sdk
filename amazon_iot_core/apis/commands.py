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
from ..errors.create_command_error import CreateCommandErrorBody, create_command_error_mapper
from ..errors.delete_command_error import DeleteCommandErrorBody, delete_command_error_mapper
from ..errors.get_command_error import GetCommandErrorBody, get_command_error_mapper
from ..errors.list_commands_error import ListCommandsErrorBody, list_commands_error_mapper
from ..errors.update_command_error import UpdateCommandErrorBody, update_command_error_mapper
from ..models.commands_request import CommandsRequest, CommandsRequestDict
from ..models.commands_request_update_command import CommandsRequestUpdateCommand, CommandsRequestUpdateCommandDict
from ..models.create_command_response import CreateCommandResponse
from ..models.delete_command_response import DeleteCommandResponse
from ..models.enums.namespace_list_commands import NamespaceListCommandsOrStr
from ..models.enums.sort_order_aws_io_t_commands_api import SortOrderAwsIoTCommandsApiOrStr
from ..models.get_command_response import GetCommandResponse
from ..models.list_commands_response import ListCommandsResponse
from ..models.update_command_response import UpdateCommandResponse
from ..server.server import Server


class Commands:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CommandsWithRawResponse(client, server, auth)

    def create_command(
        self,
        command_id: str,
        *,
        body: CommandsRequest | CommandsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCommandResponse:
        """Creates a command. A command contains reusable configurations that can be applied before they are sent to the
        devices.

        Args:
            command_id: A unique identifier for the command. We recommend using UUID. Alpha-numeric characters, hyphens,
                and underscores are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ServiceQuotaExceededException |
                ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_command(command_id, body=body, request_options=request_options))

    def delete_command(
        self, command_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteCommandResponse:
        """Delete a command resource.

        Args:
            command_id: The unique identifier of the command to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | ConflictException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_command(command_id, request_options=request_options))

    def get_command(
        self, command_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCommandResponse:
        """Gets information about the specified command.

        Args:
            command_id: The unique identifier of the command for which you want to retrieve information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.get_command(command_id, request_options=request_options))

    def list_commands(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        namespace: NamespaceListCommandsOrStr | None = None,
        command_parameter_name: str | None = None,
        sort_order: SortOrderAwsIoTCommandsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCommandsResponse:
        """List all commands in your account.

        Args:
            max_results: The maximum number of results to return in this operation. By default, the API returns up to a
                maximum of 25 results. You can override this default value to return up to a maximum of 100 results for
                this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            namespace: The namespace of the command. By default, the API returns all commands that have been created for
                both AWS-IoT and AWS-IoT-FleetWise namespaces. You can override this default value if you want to return
                all commands that have been created only for a specific namespace.
            command_parameter_name: A filter that can be used to display the list of commands that have a specific
                command parameter name.
            sort_order: Specify whether to list the commands that you have created in the ascending or descending order.
                By default, the API returns all commands in the descending order based on the time that they were
                created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_commands(
                max_results=max_results,
                next_token=next_token,
                namespace=namespace,
                command_parameter_name=command_parameter_name,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    def update_command(
        self,
        command_id: str,
        *,
        body: CommandsRequestUpdateCommand | CommandsRequestUpdateCommandDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCommandResponse:
        """Update information about a command or mark a command for deprecation.

        Args:
            command_id: The unique identifier of the command to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_command(command_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CommandsWithRawResponse:
        return self._with_raw_response


class AsyncCommands:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCommandsWithRawResponse(client, server, auth)

    async def create_command(
        self,
        command_id: str,
        *,
        body: CommandsRequest | CommandsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCommandResponse:
        """Creates a command. A command contains reusable configurations that can be applied before they are sent to the
        devices.

        Args:
            command_id: A unique identifier for the command. We recommend using UUID. Alpha-numeric characters, hyphens,
                and underscores are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ServiceQuotaExceededException |
                ConflictException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_command(command_id, body=body, request_options=request_options)
        )

    async def delete_command(
        self, command_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteCommandResponse:
        """Delete a command resource.

        Args:
            command_id: The unique identifier of the command to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | ConflictException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_command(command_id, request_options=request_options))

    async def get_command(
        self, command_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCommandResponse:
        """Gets information about the specified command.

        Args:
            command_id: The unique identifier of the command for which you want to retrieve information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException; ValidationException
                ``error`` is ``ThrottlingException | ResourceNotFoundException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.get_command(command_id, request_options=request_options))

    async def list_commands(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        namespace: NamespaceListCommandsOrStr | None = None,
        command_parameter_name: str | None = None,
        sort_order: SortOrderAwsIoTCommandsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCommandsResponse:
        """List all commands in your account.

        Args:
            max_results: The maximum number of results to return in this operation. By default, the API returns up to a
                maximum of 25 results. You can override this default value to return up to a maximum of 100 results for
                this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            namespace: The namespace of the command. By default, the API returns all commands that have been created for
                both AWS-IoT and AWS-IoT-FleetWise namespaces. You can override this default value if you want to return
                all commands that have been created only for a specific namespace.
            command_parameter_name: A filter that can be used to display the list of commands that have a specific
                command parameter name.
            sort_order: Specify whether to list the commands that you have created in the ascending or descending order.
                By default, the API returns all commands in the descending order based on the time that they were
                created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException; ValidationException ``error`` is
                ``ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_commands(
                max_results=max_results,
                next_token=next_token,
                namespace=namespace,
                command_parameter_name=command_parameter_name,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    async def update_command(
        self,
        command_id: str,
        *,
        body: CommandsRequestUpdateCommand | CommandsRequestUpdateCommandDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCommandResponse:
        """Update information about a command or mark a command for deprecation.

        Args:
            command_id: The unique identifier of the command to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException;
                ValidationException ``error`` is ``ThrottlingException | ResourceNotFoundException | ConflictException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_command(command_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCommandsWithRawResponse:
        return self._with_raw_response


class CommandsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_command(
        self,
        command_id: str,
        *,
        body: CommandsRequest | CommandsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCommandResponse, CreateCommandErrorBody]:
        """Creates a command. A command contains reusable configurations that can be applied before they are sent to the
        devices.

        Args:
            command_id: A unique identifier for the command. We recommend using UUID. Alpha-numeric characters, hyphens,
                and underscores are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/commands/{commandId}"),
            path_params=[param[str]("commandId", command_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommandsRequest | CommandsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCommandResponse],
            error_mapper=create_command_error_mapper,
            request_options=request_options,
        )

    def delete_command(
        self, command_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCommandResponse, DeleteCommandErrorBody]:
        """Delete a command resource.

        Args:
            command_id: The unique identifier of the command to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/commands/{commandId}"),
            path_params=[param[str]("commandId", command_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteCommandResponse],
            error_mapper=delete_command_error_mapper,
            request_options=request_options,
        )

    def get_command(
        self, command_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCommandResponse, GetCommandErrorBody]:
        """Gets information about the specified command.

        Args:
            command_id: The unique identifier of the command for which you want to retrieve information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/commands/{commandId}"),
            path_params=[param[str]("commandId", command_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCommandResponse],
            error_mapper=get_command_error_mapper,
            request_options=request_options,
        )

    def list_commands(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        namespace: NamespaceListCommandsOrStr | None = None,
        command_parameter_name: str | None = None,
        sort_order: SortOrderAwsIoTCommandsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCommandsResponse, ListCommandsErrorBody]:
        """List all commands in your account.

        Args:
            max_results: The maximum number of results to return in this operation. By default, the API returns up to a
                maximum of 25 results. You can override this default value to return up to a maximum of 100 results for
                this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            namespace: The namespace of the command. By default, the API returns all commands that have been created for
                both AWS-IoT and AWS-IoT-FleetWise namespaces. You can override this default value if you want to return
                all commands that have been created only for a specific namespace.
            command_parameter_name: A filter that can be used to display the list of commands that have a specific
                command parameter name.
            sort_order: Specify whether to list the commands that you have created in the ascending or descending order.
                By default, the API returns all commands in the descending order based on the time that they were
                created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/commands"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[NamespaceListCommandsOrStr | None]("namespace", namespace),
                param[str | None]("commandParameterName", command_parameter_name),
                param[SortOrderAwsIoTCommandsApiOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCommandsResponse],
            error_mapper=list_commands_error_mapper,
            request_options=request_options,
        )

    def update_command(
        self,
        command_id: str,
        *,
        body: CommandsRequestUpdateCommand | CommandsRequestUpdateCommandDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCommandResponse, UpdateCommandErrorBody]:
        """Update information about a command or mark a command for deprecation.

        Args:
            command_id: The unique identifier of the command to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/commands/{commandId}"),
            path_params=[param[str]("commandId", command_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommandsRequestUpdateCommand | CommandsRequestUpdateCommandDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCommandResponse],
            error_mapper=update_command_error_mapper,
            request_options=request_options,
        )


class AsyncCommandsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_command(
        self,
        command_id: str,
        *,
        body: CommandsRequest | CommandsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCommandResponse, CreateCommandErrorBody]:
        """Creates a command. A command contains reusable configurations that can be applied before they are sent to the
        devices.

        Args:
            command_id: A unique identifier for the command. We recommend using UUID. Alpha-numeric characters, hyphens,
                and underscores are valid for use here.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/commands/{commandId}"),
            path_params=[param[str]("commandId", command_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommandsRequest | CommandsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCommandResponse],
            error_mapper=create_command_error_mapper,
            request_options=request_options,
        )

    async def delete_command(
        self, command_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteCommandResponse, DeleteCommandErrorBody]:
        """Delete a command resource.

        Args:
            command_id: The unique identifier of the command to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/commands/{commandId}"),
            path_params=[param[str]("commandId", command_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteCommandResponse],
            error_mapper=delete_command_error_mapper,
            request_options=request_options,
        )

    async def get_command(
        self, command_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCommandResponse, GetCommandErrorBody]:
        """Gets information about the specified command.

        Args:
            command_id: The unique identifier of the command for which you want to retrieve information.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/commands/{commandId}"),
            path_params=[param[str]("commandId", command_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCommandResponse],
            error_mapper=get_command_error_mapper,
            request_options=request_options,
        )

    async def list_commands(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        namespace: NamespaceListCommandsOrStr | None = None,
        command_parameter_name: str | None = None,
        sort_order: SortOrderAwsIoTCommandsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCommandsResponse, ListCommandsErrorBody]:
        """List all commands in your account.

        Args:
            max_results: The maximum number of results to return in this operation. By default, the API returns up to a
                maximum of 25 results. You can override this default value to return up to a maximum of 100 results for
                this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            namespace: The namespace of the command. By default, the API returns all commands that have been created for
                both AWS-IoT and AWS-IoT-FleetWise namespaces. You can override this default value if you want to return
                all commands that have been created only for a specific namespace.
            command_parameter_name: A filter that can be used to display the list of commands that have a specific
                command parameter name.
            sort_order: Specify whether to list the commands that you have created in the ascending or descending order.
                By default, the API returns all commands in the descending order based on the time that they were
                created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/commands"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[NamespaceListCommandsOrStr | None]("namespace", namespace),
                param[str | None]("commandParameterName", command_parameter_name),
                param[SortOrderAwsIoTCommandsApiOrStr | None]("sortOrder", sort_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCommandsResponse],
            error_mapper=list_commands_error_mapper,
            request_options=request_options,
        )

    async def update_command(
        self,
        command_id: str,
        *,
        body: CommandsRequestUpdateCommand | CommandsRequestUpdateCommandDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCommandResponse, UpdateCommandErrorBody]:
        """Update information about a command or mark a command for deprecation.

        Args:
            command_id: The unique identifier of the command to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/commands/{commandId}"),
            path_params=[param[str]("commandId", command_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CommandsRequestUpdateCommand | CommandsRequestUpdateCommandDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCommandResponse],
            error_mapper=update_command_error_mapper,
            request_options=request_options,
        )
