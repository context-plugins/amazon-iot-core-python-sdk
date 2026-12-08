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
from ..errors.cancel_certificate_transfer_error import (
    CancelCertificateTransferErrorBody,
    cancel_certificate_transfer_error_mapper,
)
from ..server.server import Server


class CancelCertificateTransfer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CancelCertificateTransferWithRawResponse(client, server, auth)

    def cancel_certificate_transfer(
        self, certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Cancels a pending transfer for the specified certificate. Note Only the transfer source account can use this
        operation to cancel a transfer. (Transfer destinations can use RejectCertificateTransfer instead.) After
        transfer, IoT returns the certificate to the source account in the INACTIVE state. After the destination account
        has accepted the transfer, the transfer cannot be cancelled. After a certificate transfer is cancelled, the
        status of the certificate changes from PENDING_TRANSFER to INACTIVE. Requires permission to access the
        CancelCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            self._with_raw_response.cancel_certificate_transfer(certificate_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CancelCertificateTransferWithRawResponse:
        return self._with_raw_response


class AsyncCancelCertificateTransfer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCancelCertificateTransferWithRawResponse(client, server, auth)

    async def cancel_certificate_transfer(
        self, certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Cancels a pending transfer for the specified certificate. Note Only the transfer source account can use this
        operation to cancel a transfer. (Transfer destinations can use RejectCertificateTransfer instead.) After
        transfer, IoT returns the certificate to the source account in the INACTIVE state. After the destination account
        has accepted the transfer, the transfer cannot be cancelled. After a certificate transfer is cancelled, the
        status of the certificate changes from PENDING_TRANSFER to INACTIVE. Requires permission to access the
        CancelCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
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
            await self._with_raw_response.cancel_certificate_transfer(certificate_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCancelCertificateTransferWithRawResponse:
        return self._with_raw_response


class CancelCertificateTransferWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_certificate_transfer(
        self, certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, CancelCertificateTransferErrorBody]:
        """Cancels a pending transfer for the specified certificate. Note Only the transfer source account can use this
        operation to cancel a transfer. (Transfer destinations can use RejectCertificateTransfer instead.) After
        transfer, IoT returns the certificate to the source account in the INACTIVE state. After the destination account
        has accepted the transfer, the transfer cannot be cancelled. After a certificate transfer is cancelled, the
        status of the certificate changes from PENDING_TRANSFER to INACTIVE. Requires permission to access the
        CancelCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/cancel-certificate-transfer/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=cancel_certificate_transfer_error_mapper,
            request_options=request_options,
        )


class AsyncCancelCertificateTransferWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_certificate_transfer(
        self, certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, CancelCertificateTransferErrorBody]:
        """Cancels a pending transfer for the specified certificate. Note Only the transfer source account can use this
        operation to cancel a transfer. (Transfer destinations can use RejectCertificateTransfer instead.) After
        transfer, IoT returns the certificate to the source account in the INACTIVE state. After the destination account
        has accepted the transfer, the transfer cannot be cancelled. After a certificate transfer is cancelled, the
        status of the certificate changes from PENDING_TRANSFER to INACTIVE. Requires permission to access the
        CancelCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/cancel-certificate-transfer/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=cancel_certificate_transfer_error_mapper,
            request_options=request_options,
        )
