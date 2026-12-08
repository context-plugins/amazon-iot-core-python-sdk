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
from ..errors.transfer_certificate_error import TransferCertificateErrorBody, transfer_certificate_error_mapper
from ..models.transfer_certificate_request import TransferCertificateRequest, TransferCertificateRequestDict
from ..models.transfer_certificate_response import TransferCertificateResponse
from ..server.server import Server


class TransferCertificate:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TransferCertificateWithRawResponse(client, server, auth)

    def transfer_certificate(
        self,
        certificate_id: str,
        target_aws_account: str,
        *,
        body: TransferCertificateRequest | TransferCertificateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TransferCertificateResponse:
        """Transfers the specified certificate to the specified Amazon Web Services account. Requires permission to
        access the TransferCertificate action. You can cancel the transfer until it is accepted by the recipient. No
        notification is sent to the transfer destination's account. The caller is responsible for notifying the transfer
        target. The certificate being transferred must not be in the ACTIVE state. You can use the UpdateCertificate
        action to deactivate it. The certificate must not have any policies attached to it. You can use the DetachPolicy
        action to detach them. Customer managed key behavior: When you use a customer managed key to encrypt your data
        and then transfer the certificate to a customer in a different account using the TransferCertificate operation,
        the certificates will no longer be encrypted by their customer managed key configuration. During the transfer
        process, certificates are encrypted using Amazon Web Services IoT Core owned keys. While a certificate is in the
        PENDING_TRANSFER state, it's always protected by Amazon Web Services IoT Core owned keys, regardless of the
        customer managed key configuration of either the source or destination account. Once the transfer

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            target_aws_account: The Amazon Web Services account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateStateException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException TransferConflictException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                CertificateStateException | TransferConflictException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.transfer_certificate(
                certificate_id, target_aws_account, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TransferCertificateWithRawResponse:
        return self._with_raw_response


class AsyncTransferCertificate:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTransferCertificateWithRawResponse(client, server, auth)

    async def transfer_certificate(
        self,
        certificate_id: str,
        target_aws_account: str,
        *,
        body: TransferCertificateRequest | TransferCertificateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TransferCertificateResponse:
        """Transfers the specified certificate to the specified Amazon Web Services account. Requires permission to
        access the TransferCertificate action. You can cancel the transfer until it is accepted by the recipient. No
        notification is sent to the transfer destination's account. The caller is responsible for notifying the transfer
        target. The certificate being transferred must not be in the ACTIVE state. You can use the UpdateCertificate
        action to deactivate it. The certificate must not have any policies attached to it. You can use the DetachPolicy
        action to detach them. Customer managed key behavior: When you use a customer managed key to encrypt your data
        and then transfer the certificate to a customer in a different account using the TransferCertificate operation,
        the certificates will no longer be encrypted by their customer managed key configuration. During the transfer
        process, certificates are encrypted using Amazon Web Services IoT Core owned keys. While a certificate is in the
        PENDING_TRANSFER state, it's always protected by Amazon Web Services IoT Core owned keys, regardless of the
        customer managed key configuration of either the source or destination account. Once the transfer

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            target_aws_account: The Amazon Web Services account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateStateException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException TransferConflictException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                CertificateStateException | TransferConflictException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.transfer_certificate(
                certificate_id, target_aws_account, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTransferCertificateWithRawResponse:
        return self._with_raw_response


class TransferCertificateWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def transfer_certificate(
        self,
        certificate_id: str,
        target_aws_account: str,
        *,
        body: TransferCertificateRequest | TransferCertificateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TransferCertificateResponse, TransferCertificateErrorBody]:
        """Transfers the specified certificate to the specified Amazon Web Services account. Requires permission to
        access the TransferCertificate action. You can cancel the transfer until it is accepted by the recipient. No
        notification is sent to the transfer destination's account. The caller is responsible for notifying the transfer
        target. The certificate being transferred must not be in the ACTIVE state. You can use the UpdateCertificate
        action to deactivate it. The certificate must not have any policies attached to it. You can use the DetachPolicy
        action to detach them. Customer managed key behavior: When you use a customer managed key to encrypt your data
        and then transfer the certificate to a customer in a different account using the TransferCertificate operation,
        the certificates will no longer be encrypted by their customer managed key configuration. During the transfer
        process, certificates are encrypted using Amazon Web Services IoT Core owned keys. While a certificate is in the
        PENDING_TRANSFER state, it's always protected by Amazon Web Services IoT Core owned keys, regardless of the
        customer managed key configuration of either the source or destination account. Once the transfer

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            target_aws_account: The Amazon Web Services account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/transfer-certificate/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[str]("targetAwsAccount", target_aws_account)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TransferCertificateRequest | TransferCertificateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TransferCertificateResponse],
            error_mapper=transfer_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncTransferCertificateWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def transfer_certificate(
        self,
        certificate_id: str,
        target_aws_account: str,
        *,
        body: TransferCertificateRequest | TransferCertificateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TransferCertificateResponse, TransferCertificateErrorBody]:
        """Transfers the specified certificate to the specified Amazon Web Services account. Requires permission to
        access the TransferCertificate action. You can cancel the transfer until it is accepted by the recipient. No
        notification is sent to the transfer destination's account. The caller is responsible for notifying the transfer
        target. The certificate being transferred must not be in the ACTIVE state. You can use the UpdateCertificate
        action to deactivate it. The certificate must not have any policies attached to it. You can use the DetachPolicy
        action to detach them. Customer managed key behavior: When you use a customer managed key to encrypt your data
        and then transfer the certificate to a customer in a different account using the TransferCertificate operation,
        the certificates will no longer be encrypted by their customer managed key configuration. During the transfer
        process, certificates are encrypted using Amazon Web Services IoT Core owned keys. While a certificate is in the
        PENDING_TRANSFER state, it's always protected by Amazon Web Services IoT Core owned keys, regardless of the
        customer managed key configuration of either the source or destination account. Once the transfer

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            target_aws_account: The Amazon Web Services account.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/transfer-certificate/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[str]("targetAwsAccount", target_aws_account)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TransferCertificateRequest | TransferCertificateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TransferCertificateResponse],
            error_mapper=transfer_certificate_error_mapper,
            request_options=request_options,
        )
