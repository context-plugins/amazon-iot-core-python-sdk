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
from ..errors.clear_default_authorizer_error import (
    ClearDefaultAuthorizerErrorBody,
    clear_default_authorizer_error_mapper,
)
from ..errors.describe_default_authorizer_error import (
    DescribeDefaultAuthorizerErrorBody,
    describe_default_authorizer_error_mapper,
)
from ..errors.set_default_authorizer_error import SetDefaultAuthorizerErrorBody, set_default_authorizer_error_mapper
from ..models.default_authorizer_request import DefaultAuthorizerRequest, DefaultAuthorizerRequestDict
from ..models.describe_default_authorizer_response import DescribeDefaultAuthorizerResponse
from ..models.set_default_authorizer_response import SetDefaultAuthorizerResponse
from ..server.server import Server


class DefaultAuthorizer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DefaultAuthorizerWithRawResponse(client, server, auth)

    def clear_default_authorizer(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Clears the default authorizer. Requires permission to access the ClearDefaultAuthorizer action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.clear_default_authorizer(request_options=request_options))

    def describe_default_authorizer(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDefaultAuthorizerResponse:
        """Describes the default authorizer. Requires permission to access the DescribeDefaultAuthorizer action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_default_authorizer(request_options=request_options))

    def set_default_authorizer(
        self,
        *,
        body: DefaultAuthorizerRequest | DefaultAuthorizerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SetDefaultAuthorizerResponse:
        """Sets the default authorizer. This will be used if a websocket connection is made without specifying an
        authorizer. Requires permission to access the SetDefaultAuthorizer action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | ResourceAlreadyExistsException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.set_default_authorizer(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DefaultAuthorizerWithRawResponse:
        return self._with_raw_response


class AsyncDefaultAuthorizer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDefaultAuthorizerWithRawResponse(client, server, auth)

    async def clear_default_authorizer(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Clears the default authorizer. Requires permission to access the ClearDefaultAuthorizer action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.clear_default_authorizer(request_options=request_options))

    async def describe_default_authorizer(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDefaultAuthorizerResponse:
        """Describes the default authorizer. Requires permission to access the DescribeDefaultAuthorizer action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.describe_default_authorizer(request_options=request_options))

    async def set_default_authorizer(
        self,
        *,
        body: DefaultAuthorizerRequest | DefaultAuthorizerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SetDefaultAuthorizerResponse:
        """Sets the default authorizer. This will be used if a websocket connection is made without specifying an
        authorizer. Requires permission to access the SetDefaultAuthorizer action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | ResourceAlreadyExistsException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.set_default_authorizer(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDefaultAuthorizerWithRawResponse:
        return self._with_raw_response


class DefaultAuthorizerWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def clear_default_authorizer(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ClearDefaultAuthorizerErrorBody]:
        """Clears the default authorizer. Requires permission to access the ClearDefaultAuthorizer action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/default-authorizer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=clear_default_authorizer_error_mapper,
            request_options=request_options,
        )

    def describe_default_authorizer(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDefaultAuthorizerResponse, DescribeDefaultAuthorizerErrorBody]:
        """Describes the default authorizer. Requires permission to access the DescribeDefaultAuthorizer action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/default-authorizer"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDefaultAuthorizerResponse],
            error_mapper=describe_default_authorizer_error_mapper,
            request_options=request_options,
        )

    def set_default_authorizer(
        self,
        *,
        body: DefaultAuthorizerRequest | DefaultAuthorizerRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SetDefaultAuthorizerResponse, SetDefaultAuthorizerErrorBody]:
        """Sets the default authorizer. This will be used if a websocket connection is made without specifying an
        authorizer. Requires permission to access the SetDefaultAuthorizer action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/default-authorizer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DefaultAuthorizerRequest | DefaultAuthorizerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SetDefaultAuthorizerResponse],
            error_mapper=set_default_authorizer_error_mapper,
            request_options=request_options,
        )


class AsyncDefaultAuthorizerWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def clear_default_authorizer(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ClearDefaultAuthorizerErrorBody]:
        """Clears the default authorizer. Requires permission to access the ClearDefaultAuthorizer action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/default-authorizer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=clear_default_authorizer_error_mapper,
            request_options=request_options,
        )

    async def describe_default_authorizer(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDefaultAuthorizerResponse, DescribeDefaultAuthorizerErrorBody]:
        """Describes the default authorizer. Requires permission to access the DescribeDefaultAuthorizer action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/default-authorizer"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDefaultAuthorizerResponse],
            error_mapper=describe_default_authorizer_error_mapper,
            request_options=request_options,
        )

    async def set_default_authorizer(
        self,
        *,
        body: DefaultAuthorizerRequest | DefaultAuthorizerRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SetDefaultAuthorizerResponse, SetDefaultAuthorizerErrorBody]:
        """Sets the default authorizer. This will be used if a websocket connection is made without specifying an
        authorizer. Requires permission to access the SetDefaultAuthorizer action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/default-authorizer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DefaultAuthorizerRequest | DefaultAuthorizerRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SetDefaultAuthorizerResponse],
            error_mapper=set_default_authorizer_error_mapper,
            request_options=request_options,
        )
