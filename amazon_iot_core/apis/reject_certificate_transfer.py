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
from ..errors.reject_certificate_transfer_error import (
    RejectCertificateTransferErrorBody,
    reject_certificate_transfer_error_mapper,
)
from ..models.reject_certificate_transfer_request import (
    RejectCertificateTransferRequest,
    RejectCertificateTransferRequestDict,
)
from ..server.server import Server


class RejectCertificateTransfer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RejectCertificateTransferWithRawResponse(client, server, auth)

    def reject_certificate_transfer(
        self,
        certificate_id: str,
        *,
        body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Rejects a pending certificate transfer. After IoT rejects a certificate transfer, the certificate status
        changes from PENDING_TRANSFER to INACTIVE. To check for pending certificate transfers, call ListCertificates to
        enumerate your certificates. This operation can only be called by the transfer destination. After it is called,
        the certificate will be returned to the source's account in the INACTIVE state. Requires permission to access
        the RejectCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            body: The request body.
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
            self._with_raw_response.reject_certificate_transfer(
                certificate_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RejectCertificateTransferWithRawResponse:
        return self._with_raw_response


class AsyncRejectCertificateTransfer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRejectCertificateTransferWithRawResponse(client, server, auth)

    async def reject_certificate_transfer(
        self,
        certificate_id: str,
        *,
        body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Rejects a pending certificate transfer. After IoT rejects a certificate transfer, the certificate status
        changes from PENDING_TRANSFER to INACTIVE. To check for pending certificate transfers, call ListCertificates to
        enumerate your certificates. This operation can only be called by the transfer destination. After it is called,
        the certificate will be returned to the source's account in the INACTIVE state. Requires permission to access
        the RejectCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            body: The request body.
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
            await self._with_raw_response.reject_certificate_transfer(
                certificate_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRejectCertificateTransferWithRawResponse:
        return self._with_raw_response


class RejectCertificateTransferWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def reject_certificate_transfer(
        self,
        certificate_id: str,
        *,
        body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RejectCertificateTransferErrorBody]:
        """Rejects a pending certificate transfer. After IoT rejects a certificate transfer, the certificate status
        changes from PENDING_TRANSFER to INACTIVE. To check for pending certificate transfers, call ListCertificates to
        enumerate your certificates. This operation can only be called by the transfer destination. After it is called,
        the certificate will be returned to the source's account in the INACTIVE state. Requires permission to access
        the RejectCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/reject-certificate-transfer/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RejectCertificateTransferRequest | RejectCertificateTransferRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=reject_certificate_transfer_error_mapper,
            request_options=request_options,
        )


class AsyncRejectCertificateTransferWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def reject_certificate_transfer(
        self,
        certificate_id: str,
        *,
        body: RejectCertificateTransferRequest | RejectCertificateTransferRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, RejectCertificateTransferErrorBody]:
        """Rejects a pending certificate transfer. After IoT rejects a certificate transfer, the certificate status
        changes from PENDING_TRANSFER to INACTIVE. To check for pending certificate transfers, call ListCertificates to
        enumerate your certificates. This operation can only be called by the transfer destination. After it is called,
        the certificate will be returned to the source's account in the INACTIVE state. Requires permission to access
        the RejectCertificateTransfer action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/reject-certificate-transfer/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[RejectCertificateTransferRequest | RejectCertificateTransferRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=reject_certificate_transfer_error_mapper,
            request_options=request_options,
        )
