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
from ..errors.get_indexing_configuration_error import (
    GetIndexingConfigurationErrorBody,
    get_indexing_configuration_error_mapper,
)
from ..errors.update_indexing_configuration_error import (
    UpdateIndexingConfigurationErrorBody,
    update_indexing_configuration_error_mapper,
)
from ..models.get_indexing_configuration_response import (
    GetIndexingConfigurationResponse,
    GetIndexingConfigurationResponseDict,
)
from ..server.server import Server


class Indexing:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IndexingWithRawResponse(client, server, auth)

    def get_indexing_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIndexingConfigurationResponse:
        """Gets the indexing configuration. Requires permission to access the GetIndexingConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_indexing_configuration(request_options=request_options))

    def update_indexing_configuration(
        self,
        *,
        body: GetIndexingConfigurationResponse | GetIndexingConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the search configuration. Requires permission to access the UpdateIndexingConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.update_indexing_configuration(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> IndexingWithRawResponse:
        return self._with_raw_response


class AsyncIndexing:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIndexingWithRawResponse(client, server, auth)

    async def get_indexing_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIndexingConfigurationResponse:
        """Gets the indexing configuration. Requires permission to access the GetIndexingConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_indexing_configuration(request_options=request_options))

    async def update_indexing_configuration(
        self,
        *,
        body: GetIndexingConfigurationResponse | GetIndexingConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the search configuration. Requires permission to access the UpdateIndexingConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_indexing_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIndexingWithRawResponse:
        return self._with_raw_response


class IndexingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_indexing_configuration(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIndexingConfigurationResponse, GetIndexingConfigurationErrorBody]:
        """Gets the indexing configuration. Requires permission to access the GetIndexingConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/indexing/config"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIndexingConfigurationResponse],
            error_mapper=get_indexing_configuration_error_mapper,
            request_options=request_options,
        )

    def update_indexing_configuration(
        self,
        *,
        body: GetIndexingConfigurationResponse | GetIndexingConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateIndexingConfigurationErrorBody]:
        """Updates the search configuration. Requires permission to access the UpdateIndexingConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indexing/config"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetIndexingConfigurationResponse | GetIndexingConfigurationResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_indexing_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncIndexingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_indexing_configuration(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIndexingConfigurationResponse, GetIndexingConfigurationErrorBody]:
        """Gets the indexing configuration. Requires permission to access the GetIndexingConfiguration action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/indexing/config"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIndexingConfigurationResponse],
            error_mapper=get_indexing_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_indexing_configuration(
        self,
        *,
        body: GetIndexingConfigurationResponse | GetIndexingConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateIndexingConfigurationErrorBody]:
        """Updates the search configuration. Requires permission to access the UpdateIndexingConfiguration action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indexing/config"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetIndexingConfigurationResponse | GetIndexingConfigurationResponseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_indexing_configuration_error_mapper,
            request_options=request_options,
        )
