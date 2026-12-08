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
from ..errors.accept_certificate_transfer_error import (
    AcceptCertificateTransferErrorBody,
    accept_certificate_transfer_error_mapper,
)
from ..server.server import Server


class AcceptCertificateTransfer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AcceptCertificateTransferWithRawResponse(client, server, auth)

    def accept_certificate_transfer(
        self,
        certificate_id: str,
        *,
        set_as_active: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Accepts a pending certificate transfer. The default state of the certificate is INACTIVE. To check for
        pending certificate transfers, call ListCertificates to enumerate your certificates. Requires permission to
        access the AcceptCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            set_as_active: Specifies whether the certificate is active.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException TransferAlreadyCompletedException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                TransferAlreadyCompletedException | InternalFailureException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            self._with_raw_response.accept_certificate_transfer(
                certificate_id, set_as_active=set_as_active, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AcceptCertificateTransferWithRawResponse:
        return self._with_raw_response


class AsyncAcceptCertificateTransfer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAcceptCertificateTransferWithRawResponse(client, server, auth)

    async def accept_certificate_transfer(
        self,
        certificate_id: str,
        *,
        set_as_active: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Accepts a pending certificate transfer. The default state of the certificate is INACTIVE. To check for
        pending certificate transfers, call ListCertificates to enumerate your certificates. Requires permission to
        access the AcceptCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            set_as_active: Specifies whether the certificate is active.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException TransferAlreadyCompletedException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                TransferAlreadyCompletedException | InternalFailureException | ServiceUnavailableException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.accept_certificate_transfer(
                certificate_id, set_as_active=set_as_active, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAcceptCertificateTransferWithRawResponse:
        return self._with_raw_response


class AcceptCertificateTransferWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_certificate_transfer(
        self,
        certificate_id: str,
        *,
        set_as_active: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AcceptCertificateTransferErrorBody]:
        """Accepts a pending certificate transfer. The default state of the certificate is INACTIVE. To check for
        pending certificate transfers, call ListCertificates to enumerate your certificates. Requires permission to
        access the AcceptCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            set_as_active: Specifies whether the certificate is active.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/accept-certificate-transfer/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[bool | None]("setAsActive", set_as_active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=accept_certificate_transfer_error_mapper,
            request_options=request_options,
        )


class AsyncAcceptCertificateTransferWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_certificate_transfer(
        self,
        certificate_id: str,
        *,
        set_as_active: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, AcceptCertificateTransferErrorBody]:
        """Accepts a pending certificate transfer. The default state of the certificate is INACTIVE. To check for
        pending certificate transfers, call ListCertificates to enumerate your certificates. Requires permission to
        access the AcceptCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            set_as_active: Specifies whether the certificate is active.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/accept-certificate-transfer/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[bool | None]("setAsActive", set_as_active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=accept_certificate_transfer_error_mapper,
            request_options=request_options,
        )
