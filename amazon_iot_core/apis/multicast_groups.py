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
from ..errors.associate_multicast_group_with_fuota_task_error import (
    AssociateMulticastGroupWithFuotaTaskErrorBody,
    associate_multicast_group_with_fuota_task_error_mapper,
)
from ..errors.create_multicast_group_error import CreateMulticastGroupErrorBody, create_multicast_group_error_mapper
from ..errors.delete_multicast_group_error import DeleteMulticastGroupErrorBody, delete_multicast_group_error_mapper
from ..errors.disassociate_multicast_group_from_fuota_task_error import (
    DisassociateMulticastGroupFromFuotaTaskErrorBody,
    disassociate_multicast_group_from_fuota_task_error_mapper,
)
from ..errors.get_multicast_group_error import GetMulticastGroupErrorBody, get_multicast_group_error_mapper
from ..errors.list_multicast_groups_by_fuota_task_error import (
    ListMulticastGroupsByFuotaTaskErrorBody,
    list_multicast_groups_by_fuota_task_error_mapper,
)
from ..errors.list_multicast_groups_error import ListMulticastGroupsErrorBody, list_multicast_groups_error_mapper
from ..errors.update_multicast_group_error import UpdateMulticastGroupErrorBody, update_multicast_group_error_mapper
from ..models.create_multicast_group_response import CreateMulticastGroupResponse
from ..models.fuota_tasks_multicast_group_request import (
    FuotaTasksMulticastGroupRequest,
    FuotaTasksMulticastGroupRequestDict,
)
from ..models.get_multicast_group_response import GetMulticastGroupResponse
from ..models.list_multicast_groups_by_fuota_task_response import ListMulticastGroupsByFuotaTaskResponse
from ..models.list_multicast_groups_response import ListMulticastGroupsResponse
from ..models.multicast_groups_request import MulticastGroupsRequest, MulticastGroupsRequestDict
from ..models.multicast_groups_request_update_multicast_group import (
    MulticastGroupsRequestUpdateMulticastGroup,
    MulticastGroupsRequestUpdateMulticastGroupDict,
)
from ..server.server import Server


class MulticastGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MulticastGroupsWithRawResponse(client, server, auth)

    def associate_multicast_group_with_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate a multicast group with a FUOTA task.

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
        return unwrap(
            self._with_raw_response.associate_multicast_group_with_fuota_task(
                id_, body=body, request_options=request_options
            ),
        )

    def create_multicast_group(
        self,
        *,
        body: MulticastGroupsRequest | MulticastGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMulticastGroupResponse:
        """Creates a multicast group.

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
        return unwrap(self._with_raw_response.create_multicast_group(body=body, request_options=request_options))

    def delete_multicast_group(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a multicast group if it is not in use by a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_multicast_group(id_, request_options=request_options))

    def disassociate_multicast_group_from_fuota_task(
        self, id_: str, multicast_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a multicast group from a FUOTA task.

        Args:
            id_: Value sent with the request.
            multicast_group_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_multicast_group_from_fuota_task(
                id_, multicast_group_id, request_options=request_options
            ),
        )

    def get_multicast_group(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMulticastGroupResponse:
        """Gets information about a multicast group.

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
        return unwrap(self._with_raw_response.get_multicast_group(id_, request_options=request_options))

    def list_multicast_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMulticastGroupsResponse:
        """Lists the multicast groups registered to your AWS account.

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
            self._with_raw_response.list_multicast_groups(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_multicast_groups_by_fuota_task(
        self,
        id_: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMulticastGroupsByFuotaTaskResponse:
        """List all multicast groups associated with a FUOTA task.

        Args:
            id_: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: Value sent with the request.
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
            self._with_raw_response.list_multicast_groups_by_fuota_task(
                id_, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsRequestUpdateMulticastGroup | MulticastGroupsRequestUpdateMulticastGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a multicast group session.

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
        return unwrap(self._with_raw_response.update_multicast_group(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MulticastGroupsWithRawResponse:
        return self._with_raw_response


class AsyncMulticastGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMulticastGroupsWithRawResponse(client, server, auth)

    async def associate_multicast_group_with_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associate a multicast group with a FUOTA task.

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
        return unwrap(
            await self._with_raw_response.associate_multicast_group_with_fuota_task(
                id_, body=body, request_options=request_options
            ),
        )

    async def create_multicast_group(
        self,
        *,
        body: MulticastGroupsRequest | MulticastGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMulticastGroupResponse:
        """Creates a multicast group.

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
        return unwrap(await self._with_raw_response.create_multicast_group(body=body, request_options=request_options))

    async def delete_multicast_group(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a multicast group if it is not in use by a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_multicast_group(id_, request_options=request_options))

    async def disassociate_multicast_group_from_fuota_task(
        self, id_: str, multicast_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a multicast group from a FUOTA task.

        Args:
            id_: Value sent with the request.
            multicast_group_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_multicast_group_from_fuota_task(
                id_, multicast_group_id, request_options=request_options
            ),
        )

    async def get_multicast_group(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMulticastGroupResponse:
        """Gets information about a multicast group.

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
        return unwrap(await self._with_raw_response.get_multicast_group(id_, request_options=request_options))

    async def list_multicast_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMulticastGroupsResponse:
        """Lists the multicast groups registered to your AWS account.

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
            await self._with_raw_response.list_multicast_groups(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_multicast_groups_by_fuota_task(
        self,
        id_: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMulticastGroupsByFuotaTaskResponse:
        """List all multicast groups associated with a FUOTA task.

        Args:
            id_: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: Value sent with the request.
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
            await self._with_raw_response.list_multicast_groups_by_fuota_task(
                id_, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsRequestUpdateMulticastGroup | MulticastGroupsRequestUpdateMulticastGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a multicast group session.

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
        return unwrap(
            await self._with_raw_response.update_multicast_group(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncMulticastGroupsWithRawResponse:
        return self._with_raw_response


class MulticastGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_multicast_group_with_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMulticastGroupWithFuotaTaskErrorBody]:
        """Associate a multicast group with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}/multicast-group"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_multicast_group_with_fuota_task_error_mapper,
            request_options=request_options,
        )

    def create_multicast_group(
        self,
        *,
        body: MulticastGroupsRequest | MulticastGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMulticastGroupResponse, CreateMulticastGroupErrorBody]:
        """Creates a multicast group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/multicast-groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsRequest | MulticastGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMulticastGroupResponse],
            error_mapper=create_multicast_group_error_mapper,
            request_options=request_options,
        )

    def delete_multicast_group(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMulticastGroupErrorBody]:
        """Deletes a multicast group if it is not in use by a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/multicast-groups/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_multicast_group_error_mapper,
            request_options=request_options,
        )

    def disassociate_multicast_group_from_fuota_task(
        self, id_: str, multicast_group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateMulticastGroupFromFuotaTaskErrorBody]:
        """Disassociates a multicast group from a FUOTA task.

        Args:
            id_: Value sent with the request.
            multicast_group_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/fuota-tasks/{Id}/multicast-groups/{MulticastGroupId}"),
            path_params=[param[str]("Id", id_), param[str]("MulticastGroupId", multicast_group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_multicast_group_from_fuota_task_error_mapper,
            request_options=request_options,
        )

    def get_multicast_group(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMulticastGroupResponse, GetMulticastGroupErrorBody]:
        """Gets information about a multicast group.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/multicast-groups/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMulticastGroupResponse],
            error_mapper=get_multicast_group_error_mapper,
            request_options=request_options,
        )

    def list_multicast_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMulticastGroupsResponse, ListMulticastGroupsErrorBody]:
        """Lists the multicast groups registered to your AWS account.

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
            url_template=self._server.secondary("/multicast-groups"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMulticastGroupsResponse],
            error_mapper=list_multicast_groups_error_mapper,
            request_options=request_options,
        )

    def list_multicast_groups_by_fuota_task(
        self,
        id_: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMulticastGroupsByFuotaTaskResponse, ListMulticastGroupsByFuotaTaskErrorBody]:
        """List all multicast groups associated with a FUOTA task.

        Args:
            id_: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/fuota-tasks/{Id}/multicast-groups"),
            path_params=[param[str]("Id", id_)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMulticastGroupsByFuotaTaskResponse],
            error_mapper=list_multicast_groups_by_fuota_task_error_mapper,
            request_options=request_options,
        )

    def update_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsRequestUpdateMulticastGroup | MulticastGroupsRequestUpdateMulticastGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMulticastGroupErrorBody]:
        """Updates properties of a multicast group session.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/multicast-groups/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MulticastGroupsRequestUpdateMulticastGroup | MulticastGroupsRequestUpdateMulticastGroupDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_multicast_group_error_mapper,
            request_options=request_options,
        )


class AsyncMulticastGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_multicast_group_with_fuota_task(
        self,
        id_: str,
        *,
        body: FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateMulticastGroupWithFuotaTaskErrorBody]:
        """Associate a multicast group with a FUOTA task.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/fuota-tasks/{Id}/multicast-group"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FuotaTasksMulticastGroupRequest | FuotaTasksMulticastGroupRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_multicast_group_with_fuota_task_error_mapper,
            request_options=request_options,
        )

    async def create_multicast_group(
        self,
        *,
        body: MulticastGroupsRequest | MulticastGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMulticastGroupResponse, CreateMulticastGroupErrorBody]:
        """Creates a multicast group.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/multicast-groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsRequest | MulticastGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMulticastGroupResponse],
            error_mapper=create_multicast_group_error_mapper,
            request_options=request_options,
        )

    async def delete_multicast_group(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMulticastGroupErrorBody]:
        """Deletes a multicast group if it is not in use by a FUOTA task.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/multicast-groups/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_multicast_group_error_mapper,
            request_options=request_options,
        )

    async def disassociate_multicast_group_from_fuota_task(
        self, id_: str, multicast_group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateMulticastGroupFromFuotaTaskErrorBody]:
        """Disassociates a multicast group from a FUOTA task.

        Args:
            id_: Value sent with the request.
            multicast_group_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/fuota-tasks/{Id}/multicast-groups/{MulticastGroupId}"),
            path_params=[param[str]("Id", id_), param[str]("MulticastGroupId", multicast_group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_multicast_group_from_fuota_task_error_mapper,
            request_options=request_options,
        )

    async def get_multicast_group(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMulticastGroupResponse, GetMulticastGroupErrorBody]:
        """Gets information about a multicast group.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/multicast-groups/{Id}"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMulticastGroupResponse],
            error_mapper=get_multicast_group_error_mapper,
            request_options=request_options,
        )

    async def list_multicast_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMulticastGroupsResponse, ListMulticastGroupsErrorBody]:
        """Lists the multicast groups registered to your AWS account.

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
            url_template=self._server.secondary("/multicast-groups"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMulticastGroupsResponse],
            error_mapper=list_multicast_groups_error_mapper,
            request_options=request_options,
        )

    async def list_multicast_groups_by_fuota_task(
        self,
        id_: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMulticastGroupsByFuotaTaskResponse, ListMulticastGroupsByFuotaTaskErrorBody]:
        """List all multicast groups associated with a FUOTA task.

        Args:
            id_: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/fuota-tasks/{Id}/multicast-groups"),
            path_params=[param[str]("Id", id_)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMulticastGroupsByFuotaTaskResponse],
            error_mapper=list_multicast_groups_by_fuota_task_error_mapper,
            request_options=request_options,
        )

    async def update_multicast_group(
        self,
        id_: str,
        *,
        body: MulticastGroupsRequestUpdateMulticastGroup | MulticastGroupsRequestUpdateMulticastGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMulticastGroupErrorBody]:
        """Updates properties of a multicast group session.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/multicast-groups/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                MulticastGroupsRequestUpdateMulticastGroup | MulticastGroupsRequestUpdateMulticastGroupDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_multicast_group_error_mapper,
            request_options=request_options,
        )
