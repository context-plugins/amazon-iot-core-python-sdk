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
from ..errors.cancel_multicast_group_session_error import (
    CancelMulticastGroupSessionErrorBody,
    cancel_multicast_group_session_error_mapper,
)
from ..errors.get_multicast_group_session_error import (
    GetMulticastGroupSessionErrorBody,
    get_multicast_group_session_error_mapper,
)
from ..errors.start_multicast_group_session_error import (
    StartMulticastGroupSessionErrorBody,
    start_multicast_group_session_error_mapper,
)
from ..models.get_multicast_group_session_response import GetMulticastGroupSessionResponse
from ..models.multicast_groups_session_request import MulticastGroupsSessionRequest, MulticastGroupsSessionRequestDict
from ..server.server import Server


class Session:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SessionWithRawResponse(client, server, auth)

    def cancel_multicast_group_session(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels an existing multicast group session.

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
        return unwrap(self._with_raw_response.cancel_multicast_group_session(id_, request_options=request_options))

    def get_multicast_group_session(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetMulticastGroupSessionResponse:
        """Gets information about a multicast group session.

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
        return unwrap(self._with_raw_response.get_multicast_group_session(id_, request_options=request_options))

    def start_multicast_group_session(
        self,
        id_: str,
        *,
        body: MulticastGroupsSessionRequest | MulticastGroupsSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a multicast group session.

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
            self._with_raw_response.start_multicast_group_session(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SessionWithRawResponse:
        return self._with_raw_response


class AsyncSession:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSessionWithRawResponse(client, server, auth)

    async def cancel_multicast_group_session(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Cancels an existing multicast group session.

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
        return unwrap(
            await self._with_raw_response.cancel_multicast_group_session(id_, request_options=request_options)
        )

    async def get_multicast_group_session(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetMulticastGroupSessionResponse:
        """Gets information about a multicast group session.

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
        return unwrap(await self._with_raw_response.get_multicast_group_session(id_, request_options=request_options))

    async def start_multicast_group_session(
        self,
        id_: str,
        *,
        body: MulticastGroupsSessionRequest | MulticastGroupsSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Starts a multicast group session.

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
            await self._with_raw_response.start_multicast_group_session(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSessionWithRawResponse:
        return self._with_raw_response


class SessionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_multicast_group_session(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelMulticastGroupSessionErrorBody]:
        """Cancels an existing multicast group session.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/multicast-groups/{Id}/session"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cancel_multicast_group_session_error_mapper,
            request_options=request_options,
        )

    def get_multicast_group_session(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetMulticastGroupSessionResponse, GetMulticastGroupSessionErrorBody]:
        """Gets information about a multicast group session.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/multicast-groups/{Id}/session"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMulticastGroupSessionResponse],
            error_mapper=get_multicast_group_session_error_mapper,
            request_options=request_options,
        )

    def start_multicast_group_session(
        self,
        id_: str,
        *,
        body: MulticastGroupsSessionRequest | MulticastGroupsSessionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartMulticastGroupSessionErrorBody]:
        """Starts a multicast group session.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/multicast-groups/{Id}/session"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsSessionRequest | MulticastGroupsSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_multicast_group_session_error_mapper,
            request_options=request_options,
        )


class AsyncSessionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_multicast_group_session(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CancelMulticastGroupSessionErrorBody]:
        """Cancels an existing multicast group session.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/multicast-groups/{Id}/session"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cancel_multicast_group_session_error_mapper,
            request_options=request_options,
        )

    async def get_multicast_group_session(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetMulticastGroupSessionResponse, GetMulticastGroupSessionErrorBody]:
        """Gets information about a multicast group session.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/multicast-groups/{Id}/session"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMulticastGroupSessionResponse],
            error_mapper=get_multicast_group_session_error_mapper,
            request_options=request_options,
        )

    async def start_multicast_group_session(
        self,
        id_: str,
        *,
        body: MulticastGroupsSessionRequest | MulticastGroupsSessionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], StartMulticastGroupSessionErrorBody]:
        """Starts a multicast group session.

        Args:
            id_: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/multicast-groups/{Id}/session"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MulticastGroupsSessionRequest | MulticastGroupsSessionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_multicast_group_session_error_mapper,
            request_options=request_options,
        )
