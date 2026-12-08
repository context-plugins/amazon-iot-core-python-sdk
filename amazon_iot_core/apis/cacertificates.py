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
from ..errors.delete_ca_certificate2_error import DeleteCaCertificate2ErrorBody, delete_ca_certificate2_error_mapper
from ..errors.describe_ca_certificate2_error import (
    DescribeCaCertificate2ErrorBody,
    describe_ca_certificate2_error_mapper,
)
from ..errors.list_ca_certificates_error import ListCaCertificatesErrorBody, list_ca_certificates_error_mapper
from ..errors.register_ca_certificate2_error import (
    RegisterCaCertificate2ErrorBody,
    register_ca_certificate2_error_mapper,
)
from ..errors.update_ca_certificate2_error import UpdateCaCertificate2ErrorBody, update_ca_certificate2_error_mapper
from ..models.cacertificate_request import CacertificateRequest, CacertificateRequestDict
from ..models.cacertificate_request_register_ca_certificate import (
    CacertificateRequestRegisterCaCertificate,
    CacertificateRequestRegisterCaCertificateDict,
)
from ..models.describe_ca_certificate_response import DescribeCaCertificateResponse
from ..models.enums.new_auto_registration_status import NewAutoRegistrationStatusOrStr
from ..models.enums.new_status import NewStatusOrStr
from ..models.list_ca_certificates_response import ListCaCertificatesResponse
from ..models.register_ca_certificate_response import RegisterCaCertificateResponse
from ..server.server import Server


class Cacertificates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CacertificatesWithRawResponse(client, server, auth)

    def delete_ca_certificate2(
        self, certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a registered CA certificate. Requires permission to access the DeleteCACertificate action.

        Args:
            certificate_id: The ID of the certificate to delete. (The last part of the certificate ARN contains the
                certificate ID.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateStateException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                CertificateStateException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_ca_certificate2(certificate_id, request_options=request_options))

    def describe_ca_certificate2(
        self, certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeCaCertificateResponse:
        """Describes a registered CA certificate. Requires permission to access the DescribeCACertificate action.

        Args:
            certificate_id: The CA certificate identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_ca_certificate2(certificate_id, request_options=request_options))

    def list_ca_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        template_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCaCertificatesResponse:
        """Lists the CA certificates registered for your Amazon Web Services account. The results are paginated with a
        default page size of 25. You can use the returned marker to retrieve additional results. Requires permission to
        access the ListCACertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Determines the order of the results.
            template_name: The name of the provisioning template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_ca_certificates(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                template_name=template_name,
                request_options=request_options,
            ),
        )

    def register_ca_certificate2(
        self,
        *,
        set_as_active: bool | None = None,
        allow_auto_registration: bool | None = None,
        body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterCaCertificateResponse:
        """Registers a CA certificate with Amazon Web Services IoT Core. There is no limit to the number of CA
        certificates you can register in your Amazon Web Services account. You can register up to 10 CA certificates
        with the same CA subject field per Amazon Web Services account. Requires permission to access the
        RegisterCACertificate action.

        Args:
            set_as_active: A boolean value that specifies if the CA certificate is set to active. Valid values: ACTIVE |
                INACTIVE
            allow_auto_registration: Allows this CA certificate to be used for auto registration of device certificates.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException; RegistrationCodeValidationException;
                ThrottlingException InternalFailureException LimitExceededException ResourceAlreadyExistsException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``CertificateValidationException | UnauthorizedException | ResourceNotFoundException |
                ResourceAlreadyExistsException | LimitExceededException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.register_ca_certificate2(
                set_as_active=set_as_active,
                allow_auto_registration=allow_auto_registration,
                body=body,
                request_options=request_options,
            ),
        )

    def update_ca_certificate2(
        self,
        certificate_id: str,
        *,
        new_status: NewStatusOrStr | None = None,
        new_auto_registration_status: NewAutoRegistrationStatusOrStr | None = None,
        body: CacertificateRequest | CacertificateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a registered CA certificate. Requires permission to access the UpdateCACertificate action.

        Args:
            certificate_id: The CA certificate identifier.
            new_status: The updated status of the CA certificate. Note: The status value REGISTER_INACTIVE is deprecated
                and should not be used.
            new_auto_registration_status: The new value for the auto registration status. Valid values are: "ENABLE" or
                "DISABLE".
            body: The request body.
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
            self._with_raw_response.update_ca_certificate2(
                certificate_id,
                new_status=new_status,
                new_auto_registration_status=new_auto_registration_status,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CacertificatesWithRawResponse:
        return self._with_raw_response


class AsyncCacertificates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCacertificatesWithRawResponse(client, server, auth)

    async def delete_ca_certificate2(
        self, certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a registered CA certificate. Requires permission to access the DeleteCACertificate action.

        Args:
            certificate_id: The ID of the certificate to delete. (The last part of the certificate ARN contains the
                certificate ID.)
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
            await self._with_raw_response.delete_ca_certificate2(certificate_id, request_options=request_options)
        )

    async def describe_ca_certificate2(
        self, certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeCaCertificateResponse:
        """Describes a registered CA certificate. Requires permission to access the DescribeCACertificate action.

        Args:
            certificate_id: The CA certificate identifier.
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
            await self._with_raw_response.describe_ca_certificate2(certificate_id, request_options=request_options)
        )

    async def list_ca_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        template_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCaCertificatesResponse:
        """Lists the CA certificates registered for your Amazon Web Services account. The results are paginated with a
        default page size of 25. You can use the returned marker to retrieve additional results. Requires permission to
        access the ListCACertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Determines the order of the results.
            template_name: The name of the provisioning template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_ca_certificates(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                template_name=template_name,
                request_options=request_options,
            ),
        )

    async def register_ca_certificate2(
        self,
        *,
        set_as_active: bool | None = None,
        allow_auto_registration: bool | None = None,
        body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterCaCertificateResponse:
        """Registers a CA certificate with Amazon Web Services IoT Core. There is no limit to the number of CA
        certificates you can register in your Amazon Web Services account. You can register up to 10 CA certificates
        with the same CA subject field per Amazon Web Services account. Requires permission to access the
        RegisterCACertificate action.

        Args:
            set_as_active: A boolean value that specifies if the CA certificate is set to active. Valid values: ACTIVE |
                INACTIVE
            allow_auto_registration: Allows this CA certificate to be used for auto registration of device certificates.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException; RegistrationCodeValidationException;
                ThrottlingException InternalFailureException LimitExceededException ResourceAlreadyExistsException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``CertificateValidationException | UnauthorizedException | ResourceNotFoundException |
                ResourceAlreadyExistsException | LimitExceededException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.register_ca_certificate2(
                set_as_active=set_as_active,
                allow_auto_registration=allow_auto_registration,
                body=body,
                request_options=request_options,
            ),
        )

    async def update_ca_certificate2(
        self,
        certificate_id: str,
        *,
        new_status: NewStatusOrStr | None = None,
        new_auto_registration_status: NewAutoRegistrationStatusOrStr | None = None,
        body: CacertificateRequest | CacertificateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a registered CA certificate. Requires permission to access the UpdateCACertificate action.

        Args:
            certificate_id: The CA certificate identifier.
            new_status: The updated status of the CA certificate. Note: The status value REGISTER_INACTIVE is deprecated
                and should not be used.
            new_auto_registration_status: The new value for the auto registration status. Valid values are: "ENABLE" or
                "DISABLE".
            body: The request body.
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
            await self._with_raw_response.update_ca_certificate2(
                certificate_id,
                new_status=new_status,
                new_auto_registration_status=new_auto_registration_status,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCacertificatesWithRawResponse:
        return self._with_raw_response


class CacertificatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_ca_certificate2(
        self, certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCaCertificate2ErrorBody]:
        """Deletes a registered CA certificate. Requires permission to access the DeleteCACertificate action.

        Args:
            certificate_id: The ID of the certificate to delete. (The last part of the certificate ARN contains the
                certificate ID.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/cacertificate/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_ca_certificate2_error_mapper,
            request_options=request_options,
        )

    def describe_ca_certificate2(
        self, certificate_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCaCertificateResponse, DescribeCaCertificate2ErrorBody]:
        """Describes a registered CA certificate. Requires permission to access the DescribeCACertificate action.

        Args:
            certificate_id: The CA certificate identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cacertificate/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeCaCertificateResponse],
            error_mapper=describe_ca_certificate2_error_mapper,
            request_options=request_options,
        )

    def list_ca_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        template_name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCaCertificatesResponse, ListCaCertificatesErrorBody]:
        """Lists the CA certificates registered for your Amazon Web Services account. The results are paginated with a
        default page size of 25. You can use the returned marker to retrieve additional results. Requires permission to
        access the ListCACertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Determines the order of the results.
            template_name: The name of the provisioning template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cacertificates"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
                param[str | None]("templateName", template_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCaCertificatesResponse],
            error_mapper=list_ca_certificates_error_mapper,
            request_options=request_options,
        )

    def register_ca_certificate2(
        self,
        *,
        set_as_active: bool | None = None,
        allow_auto_registration: bool | None = None,
        body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCaCertificateResponse, RegisterCaCertificate2ErrorBody]:
        """Registers a CA certificate with Amazon Web Services IoT Core. There is no limit to the number of CA
        certificates you can register in your Amazon Web Services account. You can register up to 10 CA certificates
        with the same CA subject field per Amazon Web Services account. Requires permission to access the
        RegisterCACertificate action.

        Args:
            set_as_active: A boolean value that specifies if the CA certificate is set to active. Valid values: ACTIVE |
                INACTIVE
            allow_auto_registration: Allows this CA certificate to be used for auto registration of device certificates.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cacertificate"),
            query_params=[
                param[bool | None]("setAsActive", set_as_active),
                param[bool | None]("allowAutoRegistration", allow_auto_registration),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterCaCertificateResponse],
            error_mapper=register_ca_certificate2_error_mapper,
            request_options=request_options,
        )

    def update_ca_certificate2(
        self,
        certificate_id: str,
        *,
        new_status: NewStatusOrStr | None = None,
        new_auto_registration_status: NewAutoRegistrationStatusOrStr | None = None,
        body: CacertificateRequest | CacertificateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCaCertificate2ErrorBody]:
        """Updates a registered CA certificate. Requires permission to access the UpdateCACertificate action.

        Args:
            certificate_id: The CA certificate identifier.
            new_status: The updated status of the CA certificate. Note: The status value REGISTER_INACTIVE is deprecated
                and should not be used.
            new_auto_registration_status: The new value for the auto registration status. Valid values are: "ENABLE" or
                "DISABLE".
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cacertificate/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[
                param[NewStatusOrStr | None]("newStatus", new_status),
                param[NewAutoRegistrationStatusOrStr | None]("newAutoRegistrationStatus", new_auto_registration_status),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CacertificateRequest | CacertificateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_ca_certificate2_error_mapper,
            request_options=request_options,
        )


class AsyncCacertificatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_ca_certificate2(
        self, certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCaCertificate2ErrorBody]:
        """Deletes a registered CA certificate. Requires permission to access the DeleteCACertificate action.

        Args:
            certificate_id: The ID of the certificate to delete. (The last part of the certificate ARN contains the
                certificate ID.)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/cacertificate/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_ca_certificate2_error_mapper,
            request_options=request_options,
        )

    async def describe_ca_certificate2(
        self, certificate_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCaCertificateResponse, DescribeCaCertificate2ErrorBody]:
        """Describes a registered CA certificate. Requires permission to access the DescribeCACertificate action.

        Args:
            certificate_id: The CA certificate identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cacertificate/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeCaCertificateResponse],
            error_mapper=describe_ca_certificate2_error_mapper,
            request_options=request_options,
        )

    async def list_ca_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        template_name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCaCertificatesResponse, ListCaCertificatesErrorBody]:
        """Lists the CA certificates registered for your Amazon Web Services account. The results are paginated with a
        default page size of 25. You can use the returned marker to retrieve additional results. Requires permission to
        access the ListCACertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Determines the order of the results.
            template_name: The name of the provisioning template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cacertificates"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
                param[str | None]("templateName", template_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCaCertificatesResponse],
            error_mapper=list_ca_certificates_error_mapper,
            request_options=request_options,
        )

    async def register_ca_certificate2(
        self,
        *,
        set_as_active: bool | None = None,
        allow_auto_registration: bool | None = None,
        body: CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterCaCertificateResponse, RegisterCaCertificate2ErrorBody]:
        """Registers a CA certificate with Amazon Web Services IoT Core. There is no limit to the number of CA
        certificates you can register in your Amazon Web Services account. You can register up to 10 CA certificates
        with the same CA subject field per Amazon Web Services account. Requires permission to access the
        RegisterCACertificate action.

        Args:
            set_as_active: A boolean value that specifies if the CA certificate is set to active. Valid values: ACTIVE |
                INACTIVE
            allow_auto_registration: Allows this CA certificate to be used for auto registration of device certificates.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cacertificate"),
            query_params=[
                param[bool | None]("setAsActive", set_as_active),
                param[bool | None]("allowAutoRegistration", allow_auto_registration),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CacertificateRequestRegisterCaCertificate | CacertificateRequestRegisterCaCertificateDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterCaCertificateResponse],
            error_mapper=register_ca_certificate2_error_mapper,
            request_options=request_options,
        )

    async def update_ca_certificate2(
        self,
        certificate_id: str,
        *,
        new_status: NewStatusOrStr | None = None,
        new_auto_registration_status: NewAutoRegistrationStatusOrStr | None = None,
        body: CacertificateRequest | CacertificateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateCaCertificate2ErrorBody]:
        """Updates a registered CA certificate. Requires permission to access the UpdateCACertificate action.

        Args:
            certificate_id: The CA certificate identifier.
            new_status: The updated status of the CA certificate. Note: The status value REGISTER_INACTIVE is deprecated
                and should not be used.
            new_auto_registration_status: The new value for the auto registration status. Valid values are: "ENABLE" or
                "DISABLE".
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/cacertificate/{certificateId}"),
            path_params=[param[str]("certificateId", certificate_id)],
            query_params=[
                param[NewStatusOrStr | None]("newStatus", new_status),
                param[NewAutoRegistrationStatusOrStr | None]("newAutoRegistrationStatus", new_auto_registration_status),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CacertificateRequest | CacertificateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_ca_certificate2_error_mapper,
            request_options=request_options,
        )
