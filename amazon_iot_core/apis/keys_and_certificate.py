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
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_keys_and_certificate_error import (
    CreateKeysAndCertificateErrorBody,
    create_keys_and_certificate_error_mapper,
)
from ..models.create_keys_and_certificate_response import CreateKeysAndCertificateResponse
from ..server.server import Server


class KeysAndCertificate:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KeysAndCertificateWithRawResponse(client, server, auth)

    def create_keys_and_certificate(
        self, *, set_as_active: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CreateKeysAndCertificateResponse:
        """Creates a 2048-bit RSA key pair and issues an X.509 certificate using the issued public key. You can also
        call CreateKeysAndCertificate over MQTT from a device, for more information, see Provisioning MQTT API. Note
        This is the only time IoT issues the private key for this certificate, so it is important to keep it in a secure
        location. Requires permission to access the CreateKeysAndCertificate action.

        Args:
            set_as_active: Specifies whether the certificate is active.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_keys_and_certificate(
                set_as_active=set_as_active, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> KeysAndCertificateWithRawResponse:
        return self._with_raw_response


class AsyncKeysAndCertificate:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKeysAndCertificateWithRawResponse(client, server, auth)

    async def create_keys_and_certificate(
        self, *, set_as_active: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CreateKeysAndCertificateResponse:
        """Creates a 2048-bit RSA key pair and issues an X.509 certificate using the issued public key. You can also
        call CreateKeysAndCertificate over MQTT from a device, for more information, see Provisioning MQTT API. Note
        This is the only time IoT issues the private key for this certificate, so it is important to keep it in a secure
        location. Requires permission to access the CreateKeysAndCertificate action.

        Args:
            set_as_active: Specifies whether the certificate is active.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_keys_and_certificate(
                set_as_active=set_as_active, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncKeysAndCertificateWithRawResponse:
        return self._with_raw_response


class KeysAndCertificateWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_keys_and_certificate(
        self, *, set_as_active: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CreateKeysAndCertificateResponse, CreateKeysAndCertificateErrorBody]:
        """Creates a 2048-bit RSA key pair and issues an X.509 certificate using the issued public key. You can also
        call CreateKeysAndCertificate over MQTT from a device, for more information, see Provisioning MQTT API. Note
        This is the only time IoT issues the private key for this certificate, so it is important to keep it in a secure
        location. Requires permission to access the CreateKeysAndCertificate action.

        Args:
            set_as_active: Specifies whether the certificate is active.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/keys-and-certificate"),
            query_params=[param[bool | None]("setAsActive", set_as_active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateKeysAndCertificateResponse],
            error_mapper=create_keys_and_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncKeysAndCertificateWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_keys_and_certificate(
        self, *, set_as_active: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CreateKeysAndCertificateResponse, CreateKeysAndCertificateErrorBody]:
        """Creates a 2048-bit RSA key pair and issues an X.509 certificate using the issued public key. You can also
        call CreateKeysAndCertificate over MQTT from a device, for more information, see Provisioning MQTT API. Note
        This is the only time IoT issues the private key for this certificate, so it is important to keep it in a secure
        location. Requires permission to access the CreateKeysAndCertificate action.

        Args:
            set_as_active: Specifies whether the certificate is active.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/keys-and-certificate"),
            query_params=[param[bool | None]("setAsActive", set_as_active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateKeysAndCertificateResponse],
            error_mapper=create_keys_and_certificate_error_mapper,
            request_options=request_options,
        )
