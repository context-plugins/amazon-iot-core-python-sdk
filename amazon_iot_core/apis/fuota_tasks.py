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
from ..errors.create_fuota_task_error import CreateFuotaTaskErrorBody, create_fuota_task_error_mapper
from ..errors.delete_fuota_task_error import DeleteFuotaTaskErrorBody, delete_fuota_task_error_mapper
from ..errors.get_fuota_task_error import GetFuotaTaskErrorBody, get_fuota_task_error_mapper
from ..errors.list_fuota_tasks_error import ListFuotaTasksErrorBody, list_fuota_tasks_error_mapper
from ..errors.start_fuota_task_error import StartFuotaTaskErrorBody, start_fuota_task_error_mapper
from ..errors.update_fuota_task_error import UpdateFuotaTaskErrorBody, update_fuota_task_error_mapper
from ..models.create_fuota_task_response import CreateFuotaTaskResponse
from ..models.fuota_tasks_request import FuotaTasksRequest, FuotaTasksRequestDict
from ..models.fuota_tasks_request_start_fuota_task import (
    FuotaTasksRequestStartFuotaTask,
    FuotaTasksRequestStartFuotaTaskDict,
)
from ..models.fuota_tasks_request_update_fuota_task import (
    FuotaTasksRequestUpdateFuotaTask,
    FuotaTasksRequestUpdateFuotaTaskDict,
)
from ..models.get_fuota_task_response import GetFuotaTaskResponse
from ..models.list_fuota_tasks_response import ListFuotaTasksResponse
from ..server.server import Server


class FuotaTasks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FuotaTasksWithRawResponse(client, server, auth)

    def create_fuota_task(
        self,
        *,
        body: FuotaTasksRequest | FuotaTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFuotaTaskResponse:
        """Creates a FUOTA task.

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
        return unwrap(self._with_raw_response.create_fuota_task(body=body, request_options=request_options))

    def delete_fuota_task(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_fuota_task(id_, request_options=request_options))

    def get_fuota_task(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> GetFuotaTaskResponse:
        """Gets information about a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_fuota_task(id_, request_options=request_options))

    def list_fuota_tasks(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFuotaTasksResponse:
        """Lists the FUOTA tasks registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_fuota_tasks(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def start_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksRequestStartFuotaTask | FuotaTasksRequestStartFuotaTaskDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a FUOTA task.

        Args:
            id_: Value sent with the request.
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
        return unwrap(self._with_raw_response.start_fuota_task(id_, body=body, request_options=request_options))

    def update_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksRequestUpdateFuotaTask | FuotaTasksRequestUpdateFuotaTaskDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a FUOTA task.

        Args:
            id_: Value sent with the request.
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
        return unwrap(self._with_raw_response.update_fuota_task(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FuotaTasksWithRawResponse:
        return self._with_raw_response


class AsyncFuotaTasks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFuotaTasksWithRawResponse(client, server, auth)

    async def create_fuota_task(
        self,
        *,
        body: FuotaTasksRequest | FuotaTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFuotaTaskResponse:
        """Creates a FUOTA task.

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
        return unwrap(await self._with_raw_response.create_fuota_task(body=body, request_options=request_options))

    async def delete_fuota_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_fuota_task(id_, request_options=request_options))

    async def get_fuota_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFuotaTaskResponse:
        """Gets information about a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_fuota_task(id_, request_options=request_options))

    async def list_fuota_tasks(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFuotaTasksResponse:
        """Lists the FUOTA tasks registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_fuota_tasks(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def start_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksRequestStartFuotaTask | FuotaTasksRequestStartFuotaTaskDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a FUOTA task.

        Args:
            id_: Value sent with the request.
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
        return unwrap(await self._with_raw_response.start_fuota_task(id_, body=body, request_options=request_options))

    async def update_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksRequestUpdateFuotaTask | FuotaTasksRequestUpdateFuotaTaskDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a FUOTA task.

        Args:
            id_: Value sent with the request.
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
        return unwrap(await self._with_raw_response.update_fuota_task(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFuotaTasksWithRawResponse:
        return self._with_raw_response


class FuotaTasksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_fuota_task(
        self,
        *,
        body: FuotaTasksRequest | FuotaTasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFuotaTaskResponse, CreateFuotaTaskErrorBody]:
        """Creates a FUOTA task.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/fuota-tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksRequest | FuotaTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFuotaTaskResponse],
            error_mapper=create_fuota_task_error_mapper,
            request_options=request_options,
        )

    def delete_fuota_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFuotaTaskErrorBody]:
        """Deletes a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/fuota-tasks/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_fuota_task_error_mapper,
            request_options=request_options,
        )

    def get_fuota_task(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFuotaTaskResponse, GetFuotaTaskErrorBody]:
        """Gets information about a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/fuota-tasks/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFuotaTaskResponse],
            error_mapper=get_fuota_task_error_mapper,
            request_options=request_options,
        )

    def list_fuota_tasks(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFuotaTasksResponse, ListFuotaTasksErrorBody]:
        """Lists the FUOTA tasks registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/fuota-tasks"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFuotaTasksResponse],
            error_mapper=list_fuota_tasks_error_mapper,
            request_options=request_options,
        )

    def start_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksRequestStartFuotaTask | FuotaTasksRequestStartFuotaTaskDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartFuotaTaskErrorBody]:
        """Starts a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksRequestStartFuotaTask | FuotaTasksRequestStartFuotaTaskDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_fuota_task_error_mapper,
            request_options=request_options,
        )

    def update_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksRequestUpdateFuotaTask | FuotaTasksRequestUpdateFuotaTaskDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFuotaTaskErrorBody]:
        """Updates properties of a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/fuota-tasks/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksRequestUpdateFuotaTask | FuotaTasksRequestUpdateFuotaTaskDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_fuota_task_error_mapper,
            request_options=request_options,
        )


class AsyncFuotaTasksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_fuota_task(
        self,
        *,
        body: FuotaTasksRequest | FuotaTasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFuotaTaskResponse, CreateFuotaTaskErrorBody]:
        """Creates a FUOTA task.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/fuota-tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksRequest | FuotaTasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFuotaTaskResponse],
            error_mapper=create_fuota_task_error_mapper,
            request_options=request_options,
        )

    async def delete_fuota_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFuotaTaskErrorBody]:
        """Deletes a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/fuota-tasks/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_fuota_task_error_mapper,
            request_options=request_options,
        )

    async def get_fuota_task(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFuotaTaskResponse, GetFuotaTaskErrorBody]:
        """Gets information about a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/fuota-tasks/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFuotaTaskResponse],
            error_mapper=get_fuota_task_error_mapper,
            request_options=request_options,
        )

    async def list_fuota_tasks(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFuotaTasksResponse, ListFuotaTasksErrorBody]:
        """Lists the FUOTA tasks registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/fuota-tasks"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFuotaTasksResponse],
            error_mapper=list_fuota_tasks_error_mapper,
            request_options=request_options,
        )

    async def start_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksRequestStartFuotaTask | FuotaTasksRequestStartFuotaTaskDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartFuotaTaskErrorBody]:
        """Starts a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksRequestStartFuotaTask | FuotaTasksRequestStartFuotaTaskDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_fuota_task_error_mapper,
            request_options=request_options,
        )

    async def update_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksRequestUpdateFuotaTask | FuotaTasksRequestUpdateFuotaTaskDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFuotaTaskErrorBody]:
        """Updates properties of a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/fuota-tasks/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksRequestUpdateFuotaTask | FuotaTasksRequestUpdateFuotaTaskDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_fuota_task_error_mapper,
            request_options=request_options,
        )
