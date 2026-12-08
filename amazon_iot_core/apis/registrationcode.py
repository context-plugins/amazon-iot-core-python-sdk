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
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_registration_code_error import (
    DeleteRegistrationCodeErrorBody,
    delete_registration_code_error_mapper,
)
from ..errors.get_registration_code_error import GetRegistrationCodeErrorBody, get_registration_code_error_mapper
from ..models.get_registration_code_response import GetRegistrationCodeResponse
from ..server.server import Server


class Registrationcode:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RegistrationcodeWithRawResponse(client, server, auth)

    def delete_registration_code(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a CA certificate registration code. Requires permission to access the DeleteRegistrationCode action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                UnauthorizedException ``error`` is ``ThrottlingException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_registration_code(request_options=request_options))

    def get_registration_code(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetRegistrationCodeResponse:
        """Gets a registration code used to register a CA certificate with IoT. IoT will create a registration code as
        part of this API call if the registration code doesn't exist or has been deleted. If you already have a
        registration code, this API call will return the same registration code. Requires permission to access the
        GetRegistrationCode action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_registration_code(request_options=request_options))

    @property
    def with_raw_response(self) -> RegistrationcodeWithRawResponse:
        return self._with_raw_response


class AsyncRegistrationcode:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRegistrationcodeWithRawResponse(client, server, auth)

    async def delete_registration_code(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a CA certificate registration code. Requires permission to access the DeleteRegistrationCode action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException ResourceNotFoundException ServiceUnavailableException ThrottlingException
                UnauthorizedException ``error`` is ``ThrottlingException | UnauthorizedException |
                ResourceNotFoundException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_registration_code(request_options=request_options))

    async def get_registration_code(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRegistrationCodeResponse:
        """Gets a registration code used to register a CA certificate with IoT. IoT will create a registration code as
        part of this API call if the registration code doesn't exist or has been deleted. If you already have a
        registration code, this API call will return the same registration code. Requires permission to access the
        GetRegistrationCode action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_registration_code(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRegistrationcodeWithRawResponse:
        return self._with_raw_response


class RegistrationcodeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_registration_code(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRegistrationCodeErrorBody]:
        """Deletes a CA certificate registration code. Requires permission to access the DeleteRegistrationCode action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/registrationcode"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_registration_code_error_mapper,
            request_options=request_options,
        )

    def get_registration_code(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRegistrationCodeResponse, GetRegistrationCodeErrorBody]:
        """Gets a registration code used to register a CA certificate with IoT. IoT will create a registration code as
        part of this API call if the registration code doesn't exist or has been deleted. If you already have a
        registration code, this API call will return the same registration code. Requires permission to access the
        GetRegistrationCode action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/registrationcode"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRegistrationCodeResponse],
            error_mapper=get_registration_code_error_mapper,
            request_options=request_options,
        )


class AsyncRegistrationcodeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_registration_code(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRegistrationCodeErrorBody]:
        """Deletes a CA certificate registration code. Requires permission to access the DeleteRegistrationCode action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/registrationcode"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_registration_code_error_mapper,
            request_options=request_options,
        )

    async def get_registration_code(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRegistrationCodeResponse, GetRegistrationCodeErrorBody]:
        """Gets a registration code used to register a CA certificate with IoT. IoT will create a registration code as
        part of this API call if the registration code doesn't exist or has been deleted. If you already have a
        registration code, this API call will return the same registration code. Requires permission to access the
        GetRegistrationCode action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/registrationcode"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRegistrationCodeResponse],
            error_mapper=get_registration_code_error_mapper,
            request_options=request_options,
        )
