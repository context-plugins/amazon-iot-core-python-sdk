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
from ..errors.register_certificate_error import RegisterCertificateErrorBody, register_certificate_error_mapper
from ..errors.register_certificate_without_ca_error import (
    RegisterCertificateWithoutCaErrorBody,
    register_certificate_without_ca_error_mapper,
)
from ..models.certificate_register_no_ca_request import (
    CertificateRegisterNoCaRequest,
    CertificateRegisterNoCaRequestDict,
)
from ..models.certificate_register_request import CertificateRegisterRequest, CertificateRegisterRequestDict
from ..models.register_certificate_response import RegisterCertificateResponse
from ..models.register_certificate_without_ca_response import RegisterCertificateWithoutCaResponse
from ..server.server import Server


class CertificateApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CertificateApiWithRawResponse(client, server, auth)

    def register_certificate(
        self,
        *,
        set_as_active: bool | None = None,
        body: CertificateRegisterRequest | CertificateRegisterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterCertificateResponse:
        """Registers a device certificate with IoT in the same certificate mode as the signing CA. If you have more than
        one CA certificate that has the same subject field, you must specify the CA certificate that was used to sign
        the device certificate being registered. Requires permission to access the RegisterCertificate action.

        Args:
            set_as_active: A boolean value that specifies if the certificate is set to active. Valid values: ACTIVE |
                INACTIVE
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateConflictException; ResourceAlreadyExistsException CertificateStateException
                CertificateValidationException; InvalidRequestException; ThrottlingException InternalFailureException
                ServiceUnavailableException UnauthorizedException ``error`` is ``CertificateValidationException |
                UnauthorizedException | CertificateStateException | CertificateConflictException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.register_certificate(
                set_as_active=set_as_active, body=body, request_options=request_options
            ),
        )

    def register_certificate_without_ca(
        self,
        *,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterCertificateWithoutCaResponse:
        """Register a certificate that does not have a certificate authority (CA). For supported certificates, consult
        Certificate signing algorithms supported by IoT.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateStateException CertificateValidationException; InvalidRequestException;
                ThrottlingException InternalFailureException ResourceAlreadyExistsException ServiceUnavailableException
                UnauthorizedException ``error`` is ``CertificateValidationException | UnauthorizedException |
                CertificateStateException | ResourceAlreadyExistsException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.register_certificate_without_ca(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CertificateApiWithRawResponse:
        return self._with_raw_response


class AsyncCertificateApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCertificateApiWithRawResponse(client, server, auth)

    async def register_certificate(
        self,
        *,
        set_as_active: bool | None = None,
        body: CertificateRegisterRequest | CertificateRegisterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterCertificateResponse:
        """Registers a device certificate with IoT in the same certificate mode as the signing CA. If you have more than
        one CA certificate that has the same subject field, you must specify the CA certificate that was used to sign
        the device certificate being registered. Requires permission to access the RegisterCertificate action.

        Args:
            set_as_active: A boolean value that specifies if the certificate is set to active. Valid values: ACTIVE |
                INACTIVE
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateConflictException; ResourceAlreadyExistsException CertificateStateException
                CertificateValidationException; InvalidRequestException; ThrottlingException InternalFailureException
                ServiceUnavailableException UnauthorizedException ``error`` is ``CertificateValidationException |
                UnauthorizedException | CertificateStateException | CertificateConflictException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.register_certificate(
                set_as_active=set_as_active, body=body, request_options=request_options
            ),
        )

    async def register_certificate_without_ca(
        self,
        *,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterCertificateWithoutCaResponse:
        """Register a certificate that does not have a certificate authority (CA). For supported certificates, consult
        Certificate signing algorithms supported by IoT.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateStateException CertificateValidationException; InvalidRequestException;
                ThrottlingException InternalFailureException ResourceAlreadyExistsException ServiceUnavailableException
                UnauthorizedException ``error`` is ``CertificateValidationException | UnauthorizedException |
                CertificateStateException | ResourceAlreadyExistsException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.register_certificate_without_ca(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCertificateApiWithRawResponse:
        return self._with_raw_response


class CertificateApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def register_certificate(
        self,
        *,
        set_as_active: bool | None = None,
        body: CertificateRegisterRequest | CertificateRegisterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateResponse, RegisterCertificateErrorBody]:
        """Registers a device certificate with IoT in the same certificate mode as the signing CA. If you have more than
        one CA certificate that has the same subject field, you must specify the CA certificate that was used to sign
        the device certificate being registered. Requires permission to access the RegisterCertificate action.

        Args:
            set_as_active: A boolean value that specifies if the certificate is set to active. Valid values: ACTIVE |
                INACTIVE
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/certificate/register"),
            query_params=[param[bool | None]("setAsActive", set_as_active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CertificateRegisterRequest | CertificateRegisterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterCertificateResponse],
            error_mapper=register_certificate_error_mapper,
            request_options=request_options,
        )

    def register_certificate_without_ca(
        self,
        *,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCaErrorBody]:
        """Register a certificate that does not have a certificate authority (CA). For supported certificates, consult
        Certificate signing algorithms supported by IoT.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/certificate/register-no-ca"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterCertificateWithoutCaResponse],
            error_mapper=register_certificate_without_ca_error_mapper,
            request_options=request_options,
        )


class AsyncCertificateApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def register_certificate(
        self,
        *,
        set_as_active: bool | None = None,
        body: CertificateRegisterRequest | CertificateRegisterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateResponse, RegisterCertificateErrorBody]:
        """Registers a device certificate with IoT in the same certificate mode as the signing CA. If you have more than
        one CA certificate that has the same subject field, you must specify the CA certificate that was used to sign
        the device certificate being registered. Requires permission to access the RegisterCertificate action.

        Args:
            set_as_active: A boolean value that specifies if the certificate is set to active. Valid values: ACTIVE |
                INACTIVE
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/certificate/register"),
            query_params=[param[bool | None]("setAsActive", set_as_active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CertificateRegisterRequest | CertificateRegisterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterCertificateResponse],
            error_mapper=register_certificate_error_mapper,
            request_options=request_options,
        )

    async def register_certificate_without_ca(
        self,
        *,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCaErrorBody]:
        """Register a certificate that does not have a certificate authority (CA). For supported certificates, consult
        Certificate signing algorithms supported by IoT.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/certificate/register-no-ca"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterCertificateWithoutCaResponse],
            error_mapper=register_certificate_without_ca_error_mapper,
            request_options=request_options,
        )
