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
from ..errors.associate_wireless_gateway_with_certificate_error import (
    AssociateWirelessGatewayWithCertificateErrorBody,
    associate_wireless_gateway_with_certificate_error_mapper,
)
from ..errors.create_certificate_from_csr_error import (
    CreateCertificateFromCsrErrorBody,
    create_certificate_from_csr_error_mapper,
)
from ..errors.delete_certificate_error import DeleteCertificateErrorBody, delete_certificate_error_mapper
from ..errors.describe_certificate_error import DescribeCertificateErrorBody, describe_certificate_error_mapper
from ..errors.disassociate_wireless_gateway_from_certificate_error import (
    DisassociateWirelessGatewayFromCertificateErrorBody,
    disassociate_wireless_gateway_from_certificate_error_mapper,
)
from ..errors.get_wireless_gateway_certificate_error import (
    GetWirelessGatewayCertificateErrorBody,
    get_wireless_gateway_certificate_error_mapper,
)
from ..errors.list_certificates_error import ListCertificatesErrorBody, list_certificates_error_mapper
from ..errors.register_certificate2_error import RegisterCertificate2ErrorBody, register_certificate2_error_mapper
from ..errors.register_certificate_without_ca2_error import (
    RegisterCertificateWithoutCa2ErrorBody,
    register_certificate_without_ca2_error_mapper,
)
from ..errors.update_certificate_error import UpdateCertificateErrorBody, update_certificate_error_mapper
from ..models.associate_wireless_gateway_with_certificate_response import (
    AssociateWirelessGatewayWithCertificateResponse,
)
from ..models.certificate_register_no_ca_request import (
    CertificateRegisterNoCaRequest,
    CertificateRegisterNoCaRequestDict,
)
from ..models.certificate_register_request_aws_io_t_certificates_api import (
    CertificateRegisterRequestAwsIoTCertificatesApi,
    CertificateRegisterRequestAwsIoTCertificatesApiDict,
)
from ..models.certificates_request import CertificatesRequest, CertificatesRequestDict
from ..models.create_certificate_from_csr_response import CreateCertificateFromCsrResponse
from ..models.describe_certificate_response import DescribeCertificateResponse
from ..models.enums.new_status_aws_io_t_certificates_api import NewStatusAwsIoTCertificatesApiOrStr
from ..models.get_wireless_gateway_certificate_response import GetWirelessGatewayCertificateResponse
from ..models.list_certificates_response import ListCertificatesResponse
from ..models.register_certificate_response import RegisterCertificateResponse
from ..models.register_certificate_without_ca_response import RegisterCertificateWithoutCaResponse
from ..models.wireless_gateways_certificate_request import (
    WirelessGatewaysCertificateRequest,
    WirelessGatewaysCertificateRequestDict,
)
from ..server.server import Server


class Certificates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CertificatesWithRawResponse(client, server, auth)

    def associate_wireless_gateway_with_certificate(
        self,
        id_: str,
        *,
        body: WirelessGatewaysCertificateRequest | WirelessGatewaysCertificateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateWirelessGatewayWithCertificateResponse:
        """Associates a wireless gateway with a certificate.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_wireless_gateway_with_certificate(
                id_, body=body, request_options=request_options
            ),
        )

    def create_certificate_from_csr(
        self,
        *,
        set_as_active: bool | None = None,
        body: CertificatesRequest | CertificatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCertificateFromCsrResponse:
        """Creates an X.509 certificate using the specified certificate signing request. Requires permission to access
        the CreateCertificateFromCsr action. The CSR must include a public key that is either an RSA key with a length
        of at least 2048 bits or an ECC key from NIST P-256, NIST P-384, or NIST P-521 curves. For supported
        certificates, consult Certificate signing algorithms supported by IoT. Reusing the same certificate signing
        request (CSR) results in a distinct certificate. You can create multiple certificates in a batch by creating a
        directory, copying multiple .csr files into that directory, and then specifying that directory on the command
        line. The following commands show how to create a batch of certificates given a batch of CSRs. In the following
        commands, we assume that a set of CSRs are located inside of the directory my-csr-directory: On Linux and OS X,
        the command is: $ ls my-csr-directory/ | xargs -I {} aws iot create-certificate-from-csr
        --certificate-signing-request file://my-csr-directory/{} This command lists all of the CSRs in my-csr-directory
        and pipes each CSR file name to the aws iot create-certificate-from-csr Amazon Web Services CLI command to
        create a certificat

        Args:
            set_as_active: Specifies whether the certificate is active.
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
            self._with_raw_response.create_certificate_from_csr(
                set_as_active=set_as_active, body=body, request_options=request_options
            ),
        )

    def delete_certificate(
        self,
        certificate_id: str,
        *,
        force_delete: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified certificate. A certificate cannot be deleted if it has a policy or IoT thing attached
        to it or if its status is set to ACTIVE. To delete a certificate, first use the DetachPolicy action to detach
        all policies. Next, use the UpdateCertificate action to set the certificate to the INACTIVE status. Requires
        permission to access the DeleteCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            force_delete: Forces the deletion of a certificate if it is inactive and is not attached to an IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateStateException DeleteConflictException InternalFailureException
                InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | CertificateStateException | DeleteConflictException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_certificate(
                certificate_id, force_delete=force_delete, request_options=request_options
            ),
        )

    def describe_certificate(
        self, certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeCertificateResponse:
        """Gets information about the specified certificate. Requires permission to access the DescribeCertificate
        action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_certificate(certificate_id, request_options=request_options))

    def disassociate_wireless_gateway_from_certificate(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless gateway from its currently associated certificate.

        Args:
            id_: The ID of the resource to update.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_wireless_gateway_from_certificate(id_, request_options=request_options)
        )

    def get_wireless_gateway_certificate(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayCertificateResponse:
        """Gets the ID of the certificate that is currently associated with a wireless gateway.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_wireless_gateway_certificate(id_, request_options=request_options))

    def list_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCertificatesResponse:
        """Lists the certificates registered in your Amazon Web Services account. The results are paginated with a
        default page size of 25. You can use the returned marker to retrieve additional results. Requires permission to
        access the ListCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_certificates(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    def register_certificate2(
        self,
        *,
        set_as_active: bool | None = None,
        body: (
            CertificateRegisterRequestAwsIoTCertificatesApi | CertificateRegisterRequestAwsIoTCertificatesApiDict | None
        ) = None,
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
            self._with_raw_response.register_certificate2(
                set_as_active=set_as_active, body=body, request_options=request_options
            ),
        )

    def register_certificate_without_ca2(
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
            self._with_raw_response.register_certificate_without_ca2(body=body, request_options=request_options)
        )

    def update_certificate(
        self,
        certificate_id: str,
        new_status: NewStatusAwsIoTCertificatesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the status of the specified certificate. This operation is idempotent. Requires permission to access
        the UpdateCertificate action. Certificates must be in the ACTIVE state to authenticate devices that use a
        certificate to connect to IoT. Within a few minutes of updating a certificate from the ACTIVE state to any other
        state, IoT disconnects all devices that used that certificate to connect. Devices cannot use a certificate that
        is not in the ACTIVE state to reconnect.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            new_status: The new status. Note: Setting the status to PENDING_TRANSFER or PENDING_ACTIVATION will result
                in an exception being thrown. PENDING_TRANSFER and PENDING_ACTIVATION are statuses used internally by
                IoT. They are not intended for developer use. Note: The status value REGISTER_INACTIVE is deprecated and
                should not be used.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateStateException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                CertificateStateException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_certificate(certificate_id, new_status, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CertificatesWithRawResponse:
        return self._with_raw_response


class AsyncCertificates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCertificatesWithRawResponse(client, server, auth)

    async def associate_wireless_gateway_with_certificate(
        self,
        id_: str,
        *,
        body: WirelessGatewaysCertificateRequest | WirelessGatewaysCertificateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateWirelessGatewayWithCertificateResponse:
        """Associates a wireless gateway with a certificate.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_wireless_gateway_with_certificate(
                id_, body=body, request_options=request_options
            ),
        )

    async def create_certificate_from_csr(
        self,
        *,
        set_as_active: bool | None = None,
        body: CertificatesRequest | CertificatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCertificateFromCsrResponse:
        """Creates an X.509 certificate using the specified certificate signing request. Requires permission to access
        the CreateCertificateFromCsr action. The CSR must include a public key that is either an RSA key with a length
        of at least 2048 bits or an ECC key from NIST P-256, NIST P-384, or NIST P-521 curves. For supported
        certificates, consult Certificate signing algorithms supported by IoT. Reusing the same certificate signing
        request (CSR) results in a distinct certificate. You can create multiple certificates in a batch by creating a
        directory, copying multiple .csr files into that directory, and then specifying that directory on the command
        line. The following commands show how to create a batch of certificates given a batch of CSRs. In the following
        commands, we assume that a set of CSRs are located inside of the directory my-csr-directory: On Linux and OS X,
        the command is: $ ls my-csr-directory/ | xargs -I {} aws iot create-certificate-from-csr
        --certificate-signing-request file://my-csr-directory/{} This command lists all of the CSRs in my-csr-directory
        and pipes each CSR file name to the aws iot create-certificate-from-csr Amazon Web Services CLI command to
        create a certificat

        Args:
            set_as_active: Specifies whether the certificate is active.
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
            await self._with_raw_response.create_certificate_from_csr(
                set_as_active=set_as_active, body=body, request_options=request_options
            ),
        )

    async def delete_certificate(
        self,
        certificate_id: str,
        *,
        force_delete: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified certificate. A certificate cannot be deleted if it has a policy or IoT thing attached
        to it or if its status is set to ACTIVE. To delete a certificate, first use the DetachPolicy action to detach
        all policies. Next, use the UpdateCertificate action to set the certificate to the INACTIVE status. Requires
        permission to access the DeleteCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            force_delete: Forces the deletion of a certificate if it is inactive and is not attached to an IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateStateException DeleteConflictException InternalFailureException
                InvalidRequestException; ThrottlingException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | CertificateStateException | DeleteConflictException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_certificate(
                certificate_id, force_delete=force_delete, request_options=request_options
            ),
        )

    async def describe_certificate(
        self, certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeCertificateResponse:
        """Gets information about the specified certificate. Requires permission to access the DescribeCertificate
        action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_certificate(certificate_id, request_options=request_options)
        )

    async def disassociate_wireless_gateway_from_certificate(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disassociates a wireless gateway from its currently associated certificate.

        Args:
            id_: The ID of the resource to update.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_wireless_gateway_from_certificate(
                id_, request_options=request_options
            ),
        )

    async def get_wireless_gateway_certificate(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWirelessGatewayCertificateResponse:
        """Gets the ID of the certificate that is currently associated with a wireless gateway.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_wireless_gateway_certificate(id_, request_options=request_options)
        )

    async def list_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCertificatesResponse:
        """Lists the certificates registered in your Amazon Web Services account. The results are paginated with a
        default page size of 25. You can use the returned marker to retrieve additional results. Requires permission to
        access the ListCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_certificates(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    async def register_certificate2(
        self,
        *,
        set_as_active: bool | None = None,
        body: (
            CertificateRegisterRequestAwsIoTCertificatesApi | CertificateRegisterRequestAwsIoTCertificatesApiDict | None
        ) = None,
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
            await self._with_raw_response.register_certificate2(
                set_as_active=set_as_active, body=body, request_options=request_options
            ),
        )

    async def register_certificate_without_ca2(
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
            await self._with_raw_response.register_certificate_without_ca2(body=body, request_options=request_options)
        )

    async def update_certificate(
        self,
        certificate_id: str,
        new_status: NewStatusAwsIoTCertificatesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the status of the specified certificate. This operation is idempotent. Requires permission to access
        the UpdateCertificate action. Certificates must be in the ACTIVE state to authenticate devices that use a
        certificate to connect to IoT. Within a few minutes of updating a certificate from the ACTIVE state to any other
        state, IoT disconnects all devices that used that certificate to connect. Devices cannot use a certificate that
        is not in the ACTIVE state to reconnect.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            new_status: The new status. Note: Setting the status to PENDING_TRANSFER or PENDING_ACTIVATION will result
                in an exception being thrown. PENDING_TRANSFER and PENDING_ACTIVATION are statuses used internally by
                IoT. They are not intended for developer use. Note: The status value REGISTER_INACTIVE is deprecated and
                should not be used.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateStateException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                CertificateStateException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_certificate(
                certificate_id, new_status, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCertificatesWithRawResponse:
        return self._with_raw_response


class CertificatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_wireless_gateway_with_certificate(
        self,
        id_: str,
        *,
        body: WirelessGatewaysCertificateRequest | WirelessGatewaysCertificateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateWirelessGatewayWithCertificateResponse, AssociateWirelessGatewayWithCertificateErrorBody]:
        """Associates a wireless gateway with a certificate.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/wireless-gateways/{Id}/certificate"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewaysCertificateRequest | WirelessGatewaysCertificateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateWirelessGatewayWithCertificateResponse],
            error_mapper=associate_wireless_gateway_with_certificate_error_mapper,
            request_options=request_options,
        )

    def create_certificate_from_csr(
        self,
        *,
        set_as_active: bool | None = None,
        body: CertificatesRequest | CertificatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCertificateFromCsrResponse, CreateCertificateFromCsrErrorBody]:
        """Creates an X.509 certificate using the specified certificate signing request. Requires permission to access
        the CreateCertificateFromCsr action. The CSR must include a public key that is either an RSA key with a length
        of at least 2048 bits or an ECC key from NIST P-256, NIST P-384, or NIST P-521 curves. For supported
        certificates, consult Certificate signing algorithms supported by IoT. Reusing the same certificate signing
        request (CSR) results in a distinct certificate. You can create multiple certificates in a batch by creating a
        directory, copying multiple .csr files into that directory, and then specifying that directory on the command
        line. The following commands show how to create a batch of certificates given a batch of CSRs. In the following
        commands, we assume that a set of CSRs are located inside of the directory my-csr-directory: On Linux and OS X,
        the command is: $ ls my-csr-directory/ | xargs -I {} aws iot create-certificate-from-csr
        --certificate-signing-request file://my-csr-directory/{} This command lists all of the CSRs in my-csr-directory
        and pipes each CSR file name to the aws iot create-certificate-from-csr Amazon Web Services CLI command to
        create a certificat

        Args:
            set_as_active: Specifies whether the certificate is active.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/certificates"),
            query_params=[param[bool | None]("setAsActive", set_as_active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CertificatesRequest | CertificatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCertificateFromCsrResponse],
            error_mapper=create_certificate_from_csr_error_mapper,
            request_options=request_options,
        )

    def delete_certificate(
        self,
        certificate_id: str,
        *,
        force_delete: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteCertificateErrorBody]:
        """Deletes the specified certificate. A certificate cannot be deleted if it has a policy or IoT thing attached
        to it or if its status is set to ACTIVE. To delete a certificate, first use the DetachPolicy action to detach
        all policies. Next, use the UpdateCertificate action to set the certificate to the INACTIVE status. Requires
        permission to access the DeleteCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            force_delete: Forces the deletion of a certificate if it is inactive and is not attached to an IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[bool | None]("forceDelete", force_delete)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_certificate_error_mapper,
            request_options=request_options,
        )

    def describe_certificate(
        self, certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCertificateResponse, DescribeCertificateErrorBody]:
        """Gets information about the specified certificate. Requires permission to access the DescribeCertificate
        action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeCertificateResponse],
            error_mapper=describe_certificate_error_mapper,
            request_options=request_options,
        )

    def disassociate_wireless_gateway_from_certificate(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessGatewayFromCertificateErrorBody]:
        """Disassociates a wireless gateway from its currently associated certificate.

        Args:
            id_: The ID of the resource to update.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateways/{Id}/certificate"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_gateway_from_certificate_error_mapper,
            request_options=request_options,
        )

    def get_wireless_gateway_certificate(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayCertificateResponse, GetWirelessGatewayCertificateErrorBody]:
        """Gets the ID of the certificate that is currently associated with a wireless gateway.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{Id}/certificate"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWirelessGatewayCertificateResponse],
            error_mapper=get_wireless_gateway_certificate_error_mapper,
            request_options=request_options,
        )

    def list_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCertificatesResponse, ListCertificatesErrorBody]:
        """Lists the certificates registered in your Amazon Web Services account. The results are paginated with a
        default page size of 25. You can use the returned marker to retrieve additional results. Requires permission to
        access the ListCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificates"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCertificatesResponse],
            error_mapper=list_certificates_error_mapper,
            request_options=request_options,
        )

    def register_certificate2(
        self,
        *,
        set_as_active: bool | None = None,
        body: (
            CertificateRegisterRequestAwsIoTCertificatesApi | CertificateRegisterRequestAwsIoTCertificatesApiDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateResponse, RegisterCertificate2ErrorBody]:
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
            body=json_body[
                (
                    CertificateRegisterRequestAwsIoTCertificatesApi
                    | CertificateRegisterRequestAwsIoTCertificatesApiDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterCertificateResponse],
            error_mapper=register_certificate2_error_mapper,
            request_options=request_options,
        )

    def register_certificate_without_ca2(
        self,
        *,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCa2ErrorBody]:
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
            error_mapper=register_certificate_without_ca2_error_mapper,
            request_options=request_options,
        )

    def update_certificate(
        self,
        certificate_id: str,
        new_status: NewStatusAwsIoTCertificatesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCertificateErrorBody]:
        """Updates the status of the specified certificate. This operation is idempotent. Requires permission to access
        the UpdateCertificate action. Certificates must be in the ACTIVE state to authenticate devices that use a
        certificate to connect to IoT. Within a few minutes of updating a certificate from the ACTIVE state to any other
        state, IoT disconnects all devices that used that certificate to connect. Devices cannot use a certificate that
        is not in the ACTIVE state to reconnect.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            new_status: The new status. Note: Setting the status to PENDING_TRANSFER or PENDING_ACTIVATION will result
                in an exception being thrown. PENDING_TRANSFER and PENDING_ACTIVATION are statuses used internally by
                IoT. They are not intended for developer use. Note: The status value REGISTER_INACTIVE is deprecated and
                should not be used.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[NewStatusAwsIoTCertificatesApiOrStr]("newStatus", new_status)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncCertificatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_wireless_gateway_with_certificate(
        self,
        id_: str,
        *,
        body: WirelessGatewaysCertificateRequest | WirelessGatewaysCertificateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateWirelessGatewayWithCertificateResponse, AssociateWirelessGatewayWithCertificateErrorBody]:
        """Associates a wireless gateway with a certificate.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/wireless-gateways/{Id}/certificate"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewaysCertificateRequest | WirelessGatewaysCertificateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateWirelessGatewayWithCertificateResponse],
            error_mapper=associate_wireless_gateway_with_certificate_error_mapper,
            request_options=request_options,
        )

    async def create_certificate_from_csr(
        self,
        *,
        set_as_active: bool | None = None,
        body: CertificatesRequest | CertificatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCertificateFromCsrResponse, CreateCertificateFromCsrErrorBody]:
        """Creates an X.509 certificate using the specified certificate signing request. Requires permission to access
        the CreateCertificateFromCsr action. The CSR must include a public key that is either an RSA key with a length
        of at least 2048 bits or an ECC key from NIST P-256, NIST P-384, or NIST P-521 curves. For supported
        certificates, consult Certificate signing algorithms supported by IoT. Reusing the same certificate signing
        request (CSR) results in a distinct certificate. You can create multiple certificates in a batch by creating a
        directory, copying multiple .csr files into that directory, and then specifying that directory on the command
        line. The following commands show how to create a batch of certificates given a batch of CSRs. In the following
        commands, we assume that a set of CSRs are located inside of the directory my-csr-directory: On Linux and OS X,
        the command is: $ ls my-csr-directory/ | xargs -I {} aws iot create-certificate-from-csr
        --certificate-signing-request file://my-csr-directory/{} This command lists all of the CSRs in my-csr-directory
        and pipes each CSR file name to the aws iot create-certificate-from-csr Amazon Web Services CLI command to
        create a certificat

        Args:
            set_as_active: Specifies whether the certificate is active.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/certificates"),
            query_params=[param[bool | None]("setAsActive", set_as_active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CertificatesRequest | CertificatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCertificateFromCsrResponse],
            error_mapper=create_certificate_from_csr_error_mapper,
            request_options=request_options,
        )

    async def delete_certificate(
        self,
        certificate_id: str,
        *,
        force_delete: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteCertificateErrorBody]:
        """Deletes the specified certificate. A certificate cannot be deleted if it has a policy or IoT thing attached
        to it or if its status is set to ACTIVE. To delete a certificate, first use the DetachPolicy action to detach
        all policies. Next, use the UpdateCertificate action to set the certificate to the INACTIVE status. Requires
        permission to access the DeleteCertificate action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            force_delete: Forces the deletion of a certificate if it is inactive and is not attached to an IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[bool | None]("forceDelete", force_delete)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_certificate_error_mapper,
            request_options=request_options,
        )

    async def describe_certificate(
        self, certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCertificateResponse, DescribeCertificateErrorBody]:
        """Gets information about the specified certificate. Requires permission to access the DescribeCertificate
        action.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeCertificateResponse],
            error_mapper=describe_certificate_error_mapper,
            request_options=request_options,
        )

    async def disassociate_wireless_gateway_from_certificate(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DisassociateWirelessGatewayFromCertificateErrorBody]:
        """Disassociates a wireless gateway from its currently associated certificate.

        Args:
            id_: The ID of the resource to update.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateways/{Id}/certificate"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=disassociate_wireless_gateway_from_certificate_error_mapper,
            request_options=request_options,
        )

    async def get_wireless_gateway_certificate(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWirelessGatewayCertificateResponse, GetWirelessGatewayCertificateErrorBody]:
        """Gets the ID of the certificate that is currently associated with a wireless gateway.

        Args:
            id_: The ID of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{Id}/certificate"),
            path_params=[param[str]("Id", id_)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWirelessGatewayCertificateResponse],
            error_mapper=get_wireless_gateway_certificate_error_mapper,
            request_options=request_options,
        )

    async def list_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCertificatesResponse, ListCertificatesErrorBody]:
        """Lists the certificates registered in your Amazon Web Services account. The results are paginated with a
        default page size of 25. You can use the returned marker to retrieve additional results. Requires permission to
        access the ListCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificates"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCertificatesResponse],
            error_mapper=list_certificates_error_mapper,
            request_options=request_options,
        )

    async def register_certificate2(
        self,
        *,
        set_as_active: bool | None = None,
        body: (
            CertificateRegisterRequestAwsIoTCertificatesApi | CertificateRegisterRequestAwsIoTCertificatesApiDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateResponse, RegisterCertificate2ErrorBody]:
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
            body=json_body[
                (
                    CertificateRegisterRequestAwsIoTCertificatesApi
                    | CertificateRegisterRequestAwsIoTCertificatesApiDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterCertificateResponse],
            error_mapper=register_certificate2_error_mapper,
            request_options=request_options,
        )

    async def register_certificate_without_ca2(
        self,
        *,
        body: CertificateRegisterNoCaRequest | CertificateRegisterNoCaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCertificateWithoutCaResponse, RegisterCertificateWithoutCa2ErrorBody]:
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
            error_mapper=register_certificate_without_ca2_error_mapper,
            request_options=request_options,
        )

    async def update_certificate(
        self,
        certificate_id: str,
        new_status: NewStatusAwsIoTCertificatesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCertificateErrorBody]:
        """Updates the status of the specified certificate. This operation is idempotent. Requires permission to access
        the UpdateCertificate action. Certificates must be in the ACTIVE state to authenticate devices that use a
        certificate to connect to IoT. Within a few minutes of updating a certificate from the ACTIVE state to any other
        state, IoT disconnects all devices that used that certificate to connect. Devices cannot use a certificate that
        is not in the ACTIVE state to reconnect.

        Args:
            certificate_id: The ID of the certificate. (The last part of the certificate ARN contains the certificate
                ID.)
            new_status: The new status. Note: Setting the status to PENDING_TRANSFER or PENDING_ACTIVATION will result
                in an exception being thrown. PENDING_TRANSFER and PENDING_ACTIVATION are statuses used internally by
                IoT. They are not intended for developer use. Note: The status value REGISTER_INACTIVE is deprecated and
                should not be used.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/certificates/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[param[NewStatusAwsIoTCertificatesApiOrStr]("newStatus", new_status)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_certificate_error_mapper,
            request_options=request_options,
        )
