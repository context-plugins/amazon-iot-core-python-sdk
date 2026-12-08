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
from ..errors.get_logging_options_error import GetLoggingOptionsErrorBody, get_logging_options_error_mapper
from ..errors.set_logging_options_error import SetLoggingOptionsErrorBody, set_logging_options_error_mapper
from ..models.get_logging_options_response import GetLoggingOptionsResponse
from ..models.logging_options_payload import LoggingOptionsPayload, LoggingOptionsPayloadDict
from ..server.server import Server


class LoggingOptionsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LoggingOptionsApiWithRawResponse(client, server, auth)

    def get_logging_options(self, *, request_options: RequestOptionsOrDict | None = None) -> GetLoggingOptionsResponse:
        """Gets the logging options. NOTE: use of this command is not recommended. Use GetV2LoggingOptions instead.
        Requires permission to access the GetLoggingOptions action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_logging_options(request_options=request_options))

    def set_logging_options(
        self,
        *,
        body: LoggingOptionsPayload | LoggingOptionsPayloadDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging options. NOTE: use of this command is not recommended. Use SetV2LoggingOptions instead.
        Requires permission to access the SetLoggingOptions action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.set_logging_options(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> LoggingOptionsApiWithRawResponse:
        return self._with_raw_response


class AsyncLoggingOptionsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLoggingOptionsApiWithRawResponse(client, server, auth)

    async def get_logging_options(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetLoggingOptionsResponse:
        """Gets the logging options. NOTE: use of this command is not recommended. Use GetV2LoggingOptions instead.
        Requires permission to access the GetLoggingOptions action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_logging_options(request_options=request_options))

    async def set_logging_options(
        self,
        *,
        body: LoggingOptionsPayload | LoggingOptionsPayloadDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging options. NOTE: use of this command is not recommended. Use SetV2LoggingOptions instead.
        Requires permission to access the SetLoggingOptions action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.set_logging_options(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLoggingOptionsApiWithRawResponse:
        return self._with_raw_response


class LoggingOptionsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_logging_options(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetLoggingOptionsResponse, GetLoggingOptionsErrorBody]:
        """Gets the logging options. NOTE: use of this command is not recommended. Use GetV2LoggingOptions instead.
        Requires permission to access the GetLoggingOptions action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/loggingOptions"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLoggingOptionsResponse],
            error_mapper=get_logging_options_error_mapper,
            request_options=request_options,
        )

    def set_logging_options(
        self,
        *,
        body: LoggingOptionsPayload | LoggingOptionsPayloadDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetLoggingOptionsErrorBody]:
        """Sets the logging options. NOTE: use of this command is not recommended. Use SetV2LoggingOptions instead.
        Requires permission to access the SetLoggingOptions action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/loggingOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LoggingOptionsPayload | LoggingOptionsPayloadDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=set_logging_options_error_mapper,
            request_options=request_options,
        )


class AsyncLoggingOptionsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_logging_options(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetLoggingOptionsResponse, GetLoggingOptionsErrorBody]:
        """Gets the logging options. NOTE: use of this command is not recommended. Use GetV2LoggingOptions instead.
        Requires permission to access the GetLoggingOptions action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/loggingOptions"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLoggingOptionsResponse],
            error_mapper=get_logging_options_error_mapper,
            request_options=request_options,
        )

    async def set_logging_options(
        self,
        *,
        body: LoggingOptionsPayload | LoggingOptionsPayloadDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetLoggingOptionsErrorBody]:
        """Sets the logging options. NOTE: use of this command is not recommended. Use SetV2LoggingOptions instead.
        Requires permission to access the SetLoggingOptions action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/loggingOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[LoggingOptionsPayload | LoggingOptionsPayloadDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=set_logging_options_error_mapper,
            request_options=request_options,
        )
