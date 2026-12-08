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
from ..errors.untag_resource2_error import UntagResource2ErrorBody, untag_resource2_error_mapper
from ..models.untag_request import UntagRequest, UntagRequestDict
from ..server.server import Server


class Untag:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UntagWithRawResponse(client, server, auth)

    def untag_resource2(
        self,
        *,
        body: UntagRequest | UntagRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the given tags (metadata) from the resource. Requires permission to access the UntagResource action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.untag_resource2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UntagWithRawResponse:
        return self._with_raw_response


class AsyncUntag:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUntagWithRawResponse(client, server, auth)

    async def untag_resource2(
        self,
        *,
        body: UntagRequest | UntagRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the given tags (metadata) from the resource. Requires permission to access the UntagResource action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(await self._with_raw_response.untag_resource2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUntagWithRawResponse:
        return self._with_raw_response


class UntagWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def untag_resource2(
        self,
        *,
        body: UntagRequest | UntagRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResource2ErrorBody]:
        """Removes the given tags (metadata) from the resource. Requires permission to access the UntagResource action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/untag"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagRequest | UntagRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )


class AsyncUntagWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def untag_resource2(
        self,
        *,
        body: UntagRequest | UntagRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UntagResource2ErrorBody]:
        """Removes the given tags (metadata) from the resource. Requires permission to access the UntagResource action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/untag"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UntagRequest | UntagRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )
