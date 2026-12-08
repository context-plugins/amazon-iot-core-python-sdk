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
from ..errors.get_v2_logging_options2_error import GetV2LoggingOptions2ErrorBody, get_v2_logging_options2_error_mapper
from ..errors.set_v2_logging_options2_error import SetV2LoggingOptions2ErrorBody, set_v2_logging_options2_error_mapper
from ..models.get_v2_logging_options_response import GetV2LoggingOptionsResponse
from ..models.v2_logging_options_request import V2LoggingOptionsRequest, V2LoggingOptionsRequestDict
from ..server.server import Server


class V2LoggingOptions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = V2LoggingOptionsWithRawResponse(client, server, auth)

    def get_v2_logging_options2(
        self, *, verbose: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetV2LoggingOptionsResponse:
        """Gets the fine grained logging options. Requires permission to access the GetV2LoggingOptions action.

        Args:
            verbose: The flag is used to get all the event types and their respective configuration that event-based
                logging supports.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException NotConfiguredException ServiceUnavailableException ``error`` is
                ``NotConfiguredException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_v2_logging_options2(verbose=verbose, request_options=request_options))

    def set_v2_logging_options2(
        self,
        *,
        body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging options for the V2 logging service. Requires permission to access the SetV2LoggingOptions
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.set_v2_logging_options2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> V2LoggingOptionsWithRawResponse:
        return self._with_raw_response


class AsyncV2LoggingOptions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncV2LoggingOptionsWithRawResponse(client, server, auth)

    async def get_v2_logging_options2(
        self, *, verbose: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetV2LoggingOptionsResponse:
        """Gets the fine grained logging options. Requires permission to access the GetV2LoggingOptions action.

        Args:
            verbose: The flag is used to get all the event types and their respective configuration that event-based
                logging supports.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException NotConfiguredException ServiceUnavailableException ``error`` is
                ``NotConfiguredException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_v2_logging_options2(verbose=verbose, request_options=request_options)
        )

    async def set_v2_logging_options2(
        self,
        *,
        body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the logging options for the V2 logging service. Requires permission to access the SetV2LoggingOptions
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.set_v2_logging_options2(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncV2LoggingOptionsWithRawResponse:
        return self._with_raw_response


class V2LoggingOptionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_v2_logging_options2(
        self, *, verbose: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetV2LoggingOptionsResponse, GetV2LoggingOptions2ErrorBody]:
        """Gets the fine grained logging options. Requires permission to access the GetV2LoggingOptions action.

        Args:
            verbose: The flag is used to get all the event types and their respective configuration that event-based
                logging supports.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2LoggingOptions"),
            query_params=[param[bool | None]("verbose", verbose)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetV2LoggingOptionsResponse],
            error_mapper=get_v2_logging_options2_error_mapper,
            request_options=request_options,
        )

    def set_v2_logging_options2(
        self,
        *,
        body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetV2LoggingOptions2ErrorBody]:
        """Sets the logging options for the V2 logging service. Requires permission to access the SetV2LoggingOptions
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2LoggingOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=set_v2_logging_options2_error_mapper,
            request_options=request_options,
        )


class AsyncV2LoggingOptionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_v2_logging_options2(
        self, *, verbose: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetV2LoggingOptionsResponse, GetV2LoggingOptions2ErrorBody]:
        """Gets the fine grained logging options. Requires permission to access the GetV2LoggingOptions action.

        Args:
            verbose: The flag is used to get all the event types and their respective configuration that event-based
                logging supports.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v2LoggingOptions"),
            query_params=[param[bool | None]("verbose", verbose)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetV2LoggingOptionsResponse],
            error_mapper=get_v2_logging_options2_error_mapper,
            request_options=request_options,
        )

    async def set_v2_logging_options2(
        self,
        *,
        body: V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetV2LoggingOptions2ErrorBody]:
        """Sets the logging options for the V2 logging service. Requires permission to access the SetV2LoggingOptions
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v2LoggingOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2LoggingOptionsRequest | V2LoggingOptionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=set_v2_logging_options2_error_mapper,
            request_options=request_options,
        )
