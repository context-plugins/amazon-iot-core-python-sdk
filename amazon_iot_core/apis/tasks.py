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
from ..errors.create_wireless_gateway_task_error import (
    CreateWirelessGatewayTaskErrorBody,
    create_wireless_gateway_task_error_mapper,
)
from ..errors.delete_wireless_gateway_task_error import (
    DeleteWirelessGatewayTaskErrorBody,
    delete_wireless_gateway_task_error_mapper,
)
from ..errors.get_wireless_gateway_task_error import (
    GetWirelessGatewayTaskErrorBody,
    get_wireless_gateway_task_error_mapper,
)
from ..models.create_wireless_gateway_task_response import CreateWirelessGatewayTaskResponse
from ..models.get_wireless_gateway_task_response import GetWirelessGatewayTaskResponse
from ..models.wireless_gateways_tasks_request import WirelessGatewaysTasksRequest, WirelessGatewaysTasksRequestDict
from ..server.server import Server


class Tasks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TasksWithRawResponse(client, server, auth)

    def create_wireless_gateway_task(
        self,
        id_: str,
        *,
        body: WirelessGatewaysTasksRequest | WirelessGatewaysTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWirelessGatewayTaskResponse:
        """Creates a task for a wireless gateway.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_wireless_gateway_task(id_, body=body, request_options=request_options)
        )

    def delete_wireless_gateway_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a wireless gateway task.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_wireless_gateway_task(id_, request_options=request_options))

    def get_wireless_gateway_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayTaskResponse:
        """Gets information about a wireless gateway task.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_wireless_gateway_task(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> TasksWithRawResponse:
        return self._with_raw_response


class AsyncTasks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTasksWithRawResponse(client, server, auth)

    async def create_wireless_gateway_task(
        self,
        id_: str,
        *,
        body: WirelessGatewaysTasksRequest | WirelessGatewaysTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWirelessGatewayTaskResponse:
        """Creates a task for a wireless gateway.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_wireless_gateway_task(id_, body=body, request_options=request_options)
        )

    async def delete_wireless_gateway_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a wireless gateway task.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_wireless_gateway_task(id_, request_options=request_options))

    async def get_wireless_gateway_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayTaskResponse:
        """Gets information about a wireless gateway task.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_wireless_gateway_task(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTasksWithRawResponse:
        return self._with_raw_response


class TasksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_wireless_gateway_task(
        self,
        id_: str,
        *,
        body: WirelessGatewaysTasksRequest | WirelessGatewaysTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWirelessGatewayTaskResponse, CreateWirelessGatewayTaskErrorBody]:
        """Creates a task for a wireless gateway.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-gateways/{Id}/tasks"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewaysTasksRequest | WirelessGatewaysTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWirelessGatewayTaskResponse],
            error_mapper=create_wireless_gateway_task_error_mapper,
            request_options=request_options,
        )

    def delete_wireless_gateway_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessGatewayTaskErrorBody]:
        """Deletes a wireless gateway task.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateways/{Id}/tasks"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_gateway_task_error_mapper,
            request_options=request_options,
        )

    def get_wireless_gateway_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayTaskResponse, GetWirelessGatewayTaskErrorBody]:
        """Gets information about a wireless gateway task.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{Id}/tasks"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWirelessGatewayTaskResponse],
            error_mapper=get_wireless_gateway_task_error_mapper,
            request_options=request_options,
        )


class AsyncTasksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_wireless_gateway_task(
        self,
        id_: str,
        *,
        body: WirelessGatewaysTasksRequest | WirelessGatewaysTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWirelessGatewayTaskResponse, CreateWirelessGatewayTaskErrorBody]:
        """Creates a task for a wireless gateway.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-gateways/{Id}/tasks"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewaysTasksRequest | WirelessGatewaysTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWirelessGatewayTaskResponse],
            error_mapper=create_wireless_gateway_task_error_mapper,
            request_options=request_options,
        )

    async def delete_wireless_gateway_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessGatewayTaskErrorBody]:
        """Deletes a wireless gateway task.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateways/{Id}/tasks"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_gateway_task_error_mapper,
            request_options=request_options,
        )

    async def get_wireless_gateway_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayTaskResponse, GetWirelessGatewayTaskErrorBody]:
        """Gets information about a wireless gateway task.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{Id}/tasks"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWirelessGatewayTaskResponse],
            error_mapper=get_wireless_gateway_task_error_mapper,
            request_options=request_options,
        )
