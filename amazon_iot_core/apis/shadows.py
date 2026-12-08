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
from ..errors.delete_thing_shadow_error import DeleteThingShadowErrorBody, delete_thing_shadow_error_mapper
from ..errors.get_thing_shadow_error import GetThingShadowErrorBody, get_thing_shadow_error_mapper
from ..errors.update_thing_shadow_error import UpdateThingShadowErrorBody, update_thing_shadow_error_mapper
from ..models.delete_thing_shadow_response import DeleteThingShadowResponse
from ..models.get_thing_shadow_response import GetThingShadowResponse
from ..models.update_thing_shadow_response import UpdateThingShadowResponse
from ..server.server import Server


class Shadows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ShadowsWithRawResponse(client, server, auth)

    def delete_thing_shadow(
        self, thing_name: str, *, name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteThingShadowResponse:
        """Deletes the shadow for the specified thing. Requires permission to access the DeleteThingShadow action. For
        more information, see DeleteThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException UnauthorizedException
                UnsupportedDocumentEncodingException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | MethodNotAllowedException | UnsupportedDocumentEncodingException |
                ThrottlingException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_thing_shadow(thing_name, name=name, request_options=request_options)
        )

    def get_thing_shadow(
        self, thing_name: str, *, name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetThingShadowResponse:
        """Gets the shadow for the specified thing. Requires permission to access the GetThingShadow action. For more
        information, see GetThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException UnauthorizedException
                UnsupportedDocumentEncodingException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | MethodNotAllowedException | UnsupportedDocumentEncodingException |
                ThrottlingException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_thing_shadow(thing_name, name=name, request_options=request_options))

    def update_thing_shadow(
        self,
        thing_name: str,
        *,
        name: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateThingShadowResponse:
        """Updates the shadow for the specified thing. Requires permission to access the UpdateThingShadow action. For
        more information, see UpdateThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalFailureException InvalidRequestException MethodNotAllowedException
                RequestEntityTooLargeException ServiceUnavailableException ThrottlingException UnauthorizedException
                UnsupportedDocumentEncodingException ``error`` is ``InvalidRequestException | UnauthorizedException |
                MethodNotAllowedException | DataAtsIotConflictException | RequestEntityTooLargeException |
                UnsupportedDocumentEncodingException | ThrottlingException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_thing_shadow(
                thing_name, name=name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ShadowsWithRawResponse:
        return self._with_raw_response


class AsyncShadows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncShadowsWithRawResponse(client, server, auth)

    async def delete_thing_shadow(
        self, thing_name: str, *, name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteThingShadowResponse:
        """Deletes the shadow for the specified thing. Requires permission to access the DeleteThingShadow action. For
        more information, see DeleteThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException UnauthorizedException
                UnsupportedDocumentEncodingException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | MethodNotAllowedException | UnsupportedDocumentEncodingException |
                ThrottlingException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_thing_shadow(thing_name, name=name, request_options=request_options)
        )

    async def get_thing_shadow(
        self, thing_name: str, *, name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetThingShadowResponse:
        """Gets the shadow for the specified thing. Requires permission to access the GetThingShadow action. For more
        information, see GetThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException MethodNotAllowedException
                ResourceNotFoundException ServiceUnavailableException ThrottlingException UnauthorizedException
                UnsupportedDocumentEncodingException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | MethodNotAllowedException | UnsupportedDocumentEncodingException |
                ThrottlingException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_thing_shadow(thing_name, name=name, request_options=request_options)
        )

    async def update_thing_shadow(
        self,
        thing_name: str,
        *,
        name: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateThingShadowResponse:
        """Updates the shadow for the specified thing. Requires permission to access the UpdateThingShadow action. For
        more information, see UpdateThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalFailureException InvalidRequestException MethodNotAllowedException
                RequestEntityTooLargeException ServiceUnavailableException ThrottlingException UnauthorizedException
                UnsupportedDocumentEncodingException ``error`` is ``InvalidRequestException | UnauthorizedException |
                MethodNotAllowedException | DataAtsIotConflictException | RequestEntityTooLargeException |
                UnsupportedDocumentEncodingException | ThrottlingException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_thing_shadow(
                thing_name, name=name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncShadowsWithRawResponse:
        return self._with_raw_response


class ShadowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_thing_shadow(
        self, thing_name: str, *, name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteThingShadowResponse, DeleteThingShadowErrorBody]:
        """Deletes the shadow for the specified thing. Requires permission to access the DeleteThingShadow action. For
        more information, see DeleteThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.quaternary("/things/{thingName}/shadow"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteThingShadowResponse],
            error_mapper=delete_thing_shadow_error_mapper,
            request_options=request_options,
        )

    def get_thing_shadow(
        self, thing_name: str, *, name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetThingShadowResponse, GetThingShadowErrorBody]:
        """Gets the shadow for the specified thing. Requires permission to access the GetThingShadow action. For more
        information, see GetThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/things/{thingName}/shadow"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetThingShadowResponse],
            error_mapper=get_thing_shadow_error_mapper,
            request_options=request_options,
        )

    def update_thing_shadow(
        self,
        thing_name: str,
        *,
        name: str | None = None,
        body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateThingShadowResponse, UpdateThingShadowErrorBody]:
        """Updates the shadow for the specified thing. Requires permission to access the UpdateThingShadow action. For
        more information, see UpdateThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/things/{thingName}/shadow"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateThingShadowResponse],
            error_mapper=update_thing_shadow_error_mapper,
            request_options=request_options,
        )


class AsyncShadowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_thing_shadow(
        self, thing_name: str, *, name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteThingShadowResponse, DeleteThingShadowErrorBody]:
        """Deletes the shadow for the specified thing. Requires permission to access the DeleteThingShadow action. For
        more information, see DeleteThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.quaternary("/things/{thingName}/shadow"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteThingShadowResponse],
            error_mapper=delete_thing_shadow_error_mapper,
            request_options=request_options,
        )

    async def get_thing_shadow(
        self, thing_name: str, *, name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetThingShadowResponse, GetThingShadowErrorBody]:
        """Gets the shadow for the specified thing. Requires permission to access the GetThingShadow action. For more
        information, see GetThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quaternary("/things/{thingName}/shadow"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetThingShadowResponse],
            error_mapper=get_thing_shadow_error_mapper,
            request_options=request_options,
        )

    async def update_thing_shadow(
        self,
        thing_name: str,
        *,
        name: str | None = None,
        body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateThingShadowResponse, UpdateThingShadowErrorBody]:
        """Updates the shadow for the specified thing. Requires permission to access the UpdateThingShadow action. For
        more information, see UpdateThingShadow in the IoT Developer Guide.

        Args:
            thing_name: The name of the thing.
            name: The name of the shadow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/things/{thingName}/shadow"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[str | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateThingShadowResponse],
            error_mapper=update_thing_shadow_error_mapper,
            request_options=request_options,
        )
