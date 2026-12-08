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
from ..errors.create_wireless_gateway_task_definition_error import (
    CreateWirelessGatewayTaskDefinitionErrorBody,
    create_wireless_gateway_task_definition_error_mapper,
)
from ..errors.delete_wireless_gateway_task_definition_error import (
    DeleteWirelessGatewayTaskDefinitionErrorBody,
    delete_wireless_gateway_task_definition_error_mapper,
)
from ..errors.get_wireless_gateway_task_definition_error import (
    GetWirelessGatewayTaskDefinitionErrorBody,
    get_wireless_gateway_task_definition_error_mapper,
)
from ..errors.list_wireless_gateway_task_definitions_error import (
    ListWirelessGatewayTaskDefinitionsErrorBody,
    list_wireless_gateway_task_definitions_error_mapper,
)
from ..models.create_wireless_gateway_task_definition_response import CreateWirelessGatewayTaskDefinitionResponse
from ..models.enums.task_definition_type import TaskDefinitionTypeOrStr
from ..models.get_wireless_gateway_task_definition_response import GetWirelessGatewayTaskDefinitionResponse
from ..models.list_wireless_gateway_task_definitions_response import ListWirelessGatewayTaskDefinitionsResponse
from ..models.wireless_gateway_task_definitions_request import (
    WirelessGatewayTaskDefinitionsRequest,
    WirelessGatewayTaskDefinitionsRequestDict,
)
from ..server.server import Server


class WirelessGatewayTaskDefinitions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WirelessGatewayTaskDefinitionsWithRawResponse(client, server, auth)

    def create_wireless_gateway_task_definition(
        self,
        *,
        body: WirelessGatewayTaskDefinitionsRequest | WirelessGatewayTaskDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWirelessGatewayTaskDefinitionResponse:
        """Creates a gateway task definition.

        Args:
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
            self._with_raw_response.create_wireless_gateway_task_definition(body=body, request_options=request_options)
        )

    def delete_wireless_gateway_task_definition(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a wireless gateway task definition. Deleting this task definition does not affect tasks that are
        currently in progress.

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
        return unwrap(
            self._with_raw_response.delete_wireless_gateway_task_definition(id_, request_options=request_options)
        )

    def get_wireless_gateway_task_definition(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayTaskDefinitionResponse:
        """Gets information about a wireless gateway task definition.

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
        return unwrap(
            self._with_raw_response.get_wireless_gateway_task_definition(id_, request_options=request_options)
        )

    def list_wireless_gateway_task_definitions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        task_definition_type: TaskDefinitionTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWirelessGatewayTaskDefinitionsResponse:
        """List the wireless gateway tasks definitions registered to your AWS account.

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            task_definition_type: A filter to list only the wireless gateway task definitions that use this task
                definition type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_wireless_gateway_task_definitions(
                max_results=max_results,
                next_token=next_token,
                task_definition_type=task_definition_type,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> WirelessGatewayTaskDefinitionsWithRawResponse:
        return self._with_raw_response


class AsyncWirelessGatewayTaskDefinitions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWirelessGatewayTaskDefinitionsWithRawResponse(client, server, auth)

    async def create_wireless_gateway_task_definition(
        self,
        *,
        body: WirelessGatewayTaskDefinitionsRequest | WirelessGatewayTaskDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWirelessGatewayTaskDefinitionResponse:
        """Creates a gateway task definition.

        Args:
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
            await self._with_raw_response.create_wireless_gateway_task_definition(
                body=body, request_options=request_options
            ),
        )

    async def delete_wireless_gateway_task_definition(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a wireless gateway task definition. Deleting this task definition does not affect tasks that are
        currently in progress.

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
        return unwrap(
            await self._with_raw_response.delete_wireless_gateway_task_definition(id_, request_options=request_options)
        )

    async def get_wireless_gateway_task_definition(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayTaskDefinitionResponse:
        """Gets information about a wireless gateway task definition.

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
        return unwrap(
            await self._with_raw_response.get_wireless_gateway_task_definition(id_, request_options=request_options)
        )

    async def list_wireless_gateway_task_definitions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        task_definition_type: TaskDefinitionTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWirelessGatewayTaskDefinitionsResponse:
        """List the wireless gateway tasks definitions registered to your AWS account.

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            task_definition_type: A filter to list only the wireless gateway task definitions that use this task
                definition type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_wireless_gateway_task_definitions(
                max_results=max_results,
                next_token=next_token,
                task_definition_type=task_definition_type,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWirelessGatewayTaskDefinitionsWithRawResponse:
        return self._with_raw_response


class WirelessGatewayTaskDefinitionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_wireless_gateway_task_definition(
        self,
        *,
        body: WirelessGatewayTaskDefinitionsRequest | WirelessGatewayTaskDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWirelessGatewayTaskDefinitionResponse, CreateWirelessGatewayTaskDefinitionErrorBody]:
        """Creates a gateway task definition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-gateway-task-definitions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewayTaskDefinitionsRequest | WirelessGatewayTaskDefinitionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWirelessGatewayTaskDefinitionResponse],
            error_mapper=create_wireless_gateway_task_definition_error_mapper,
            request_options=request_options,
        )

    def delete_wireless_gateway_task_definition(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessGatewayTaskDefinitionErrorBody]:
        """Deletes a wireless gateway task definition. Deleting this task definition does not affect tasks that are
        currently in progress.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateway-task-definitions/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_gateway_task_definition_error_mapper,
            request_options=request_options,
        )

    def get_wireless_gateway_task_definition(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayTaskDefinitionResponse, GetWirelessGatewayTaskDefinitionErrorBody]:
        """Gets information about a wireless gateway task definition.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateway-task-definitions/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWirelessGatewayTaskDefinitionResponse],
            error_mapper=get_wireless_gateway_task_definition_error_mapper,
            request_options=request_options,
        )

    def list_wireless_gateway_task_definitions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        task_definition_type: TaskDefinitionTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessGatewayTaskDefinitionsResponse, ListWirelessGatewayTaskDefinitionsErrorBody]:
        """List the wireless gateway tasks definitions registered to your AWS account.

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            task_definition_type: A filter to list only the wireless gateway task definitions that use this task
                definition type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateway-task-definitions"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TaskDefinitionTypeOrStr | None]("taskDefinitionType", task_definition_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWirelessGatewayTaskDefinitionsResponse],
            error_mapper=list_wireless_gateway_task_definitions_error_mapper,
            request_options=request_options,
        )


class AsyncWirelessGatewayTaskDefinitionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_wireless_gateway_task_definition(
        self,
        *,
        body: WirelessGatewayTaskDefinitionsRequest | WirelessGatewayTaskDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWirelessGatewayTaskDefinitionResponse, CreateWirelessGatewayTaskDefinitionErrorBody]:
        """Creates a gateway task definition.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-gateway-task-definitions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewayTaskDefinitionsRequest | WirelessGatewayTaskDefinitionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWirelessGatewayTaskDefinitionResponse],
            error_mapper=create_wireless_gateway_task_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_wireless_gateway_task_definition(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessGatewayTaskDefinitionErrorBody]:
        """Deletes a wireless gateway task definition. Deleting this task definition does not affect tasks that are
        currently in progress.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateway-task-definitions/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_gateway_task_definition_error_mapper,
            request_options=request_options,
        )

    async def get_wireless_gateway_task_definition(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayTaskDefinitionResponse, GetWirelessGatewayTaskDefinitionErrorBody]:
        """Gets information about a wireless gateway task definition.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateway-task-definitions/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWirelessGatewayTaskDefinitionResponse],
            error_mapper=get_wireless_gateway_task_definition_error_mapper,
            request_options=request_options,
        )

    async def list_wireless_gateway_task_definitions(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        task_definition_type: TaskDefinitionTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessGatewayTaskDefinitionsResponse, ListWirelessGatewayTaskDefinitionsErrorBody]:
        """List the wireless gateway tasks definitions registered to your AWS account.

        Args:
            max_results: The maximum number of results to return in this operation.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            task_definition_type: A filter to list only the wireless gateway task definitions that use this task
                definition type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateway-task-definitions"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TaskDefinitionTypeOrStr | None]("taskDefinitionType", task_definition_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWirelessGatewayTaskDefinitionsResponse],
            error_mapper=list_wireless_gateway_task_definitions_error_mapper,
            request_options=request_options,
        )
