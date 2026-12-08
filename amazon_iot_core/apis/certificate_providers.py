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
from ..errors.create_certificate_provider_error import (
    CreateCertificateProviderErrorBody,
    create_certificate_provider_error_mapper,
)
from ..errors.delete_certificate_provider_error import (
    DeleteCertificateProviderErrorBody,
    delete_certificate_provider_error_mapper,
)
from ..errors.describe_certificate_provider_error import (
    DescribeCertificateProviderErrorBody,
    describe_certificate_provider_error_mapper,
)
from ..errors.list_certificate_providers_error import (
    ListCertificateProvidersErrorBody,
    list_certificate_providers_error_mapper,
)
from ..errors.update_certificate_provider_error import (
    UpdateCertificateProviderErrorBody,
    update_certificate_provider_error_mapper,
)
from ..models.certificate_providers_request import CertificateProvidersRequest, CertificateProvidersRequestDict
from ..models.certificate_providers_request_update_certificate_provider import (
    CertificateProvidersRequestUpdateCertificateProvider,
    CertificateProvidersRequestUpdateCertificateProviderDict,
)
from ..models.create_certificate_provider_response import CreateCertificateProviderResponse
from ..models.describe_certificate_provider_response import DescribeCertificateProviderResponse
from ..models.list_certificate_providers_response import ListCertificateProvidersResponse
from ..models.update_certificate_provider_response import UpdateCertificateProviderResponse
from ..server.server import Server


class CertificateProviders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CertificateProvidersWithRawResponse(client, server, auth)

    def create_certificate_provider(
        self,
        certificate_provider_name: str,
        *,
        body: CertificateProvidersRequest | CertificateProvidersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCertificateProviderResponse:
        """Creates an Amazon Web Services IoT Core certificate provider. You can use Amazon Web Services IoT Core
        certificate provider to customize how to sign a certificate signing request (CSR) in IoT fleet provisioning. For
        more information, see Customizing certificate signing using Amazon Web Services IoT Core certificate provider
        from Amazon Web Services IoT Core Developer Guide. Requires permission to access the CreateCertificateProvider
        action. After you create a certificate provider, the behavior of CreateCertificateFromCsr API for fleet
        provisioning will change and all API calls to CreateCertificateFromCsr will invoke the certificate provider to
        create the certificates. It can take up to a few minutes for this behavior to change after a certificate
        provider is created.

        Args:
            certificate_provider_name: The name of the certificate provider.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_certificate_provider(
                certificate_provider_name, body=body, request_options=request_options
            ),
        )

    def delete_certificate_provider(
        self, certificate_provider_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a certificate provider. Requires permission to access the DeleteCertificateProvider action. If you
        delete the certificate provider resource, the behavior of CreateCertificateFromCsr will resume, and IoT will
        create certificates signed by IoT from a certificate signing request (CSR).

        Args:
            certificate_provider_name: The name of the certificate provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_certificate_provider(
                certificate_provider_name, request_options=request_options
            ),
        )

    def describe_certificate_provider(
        self, certificate_provider_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeCertificateProviderResponse:
        """Describes a certificate provider. Requires permission to access the DescribeCertificateProvider action.

        Args:
            certificate_provider_name: The name of the certificate provider.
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
            self._with_raw_response.describe_certificate_provider(
                certificate_provider_name, request_options=request_options
            ),
        )

    def list_certificate_providers(
        self,
        *,
        next_token: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCertificateProvidersResponse:
        """Lists all your certificate providers in your Amazon Web Services account. Requires permission to access the
        ListCertificateProviders action.

        Args:
            next_token: The token for the next set of results, or null if there are no more results.
            is_ascending_order: Returns the list of certificate providers in ascending alphabetical order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_certificate_providers(
                next_token=next_token, is_ascending_order=is_ascending_order, request_options=request_options
            ),
        )

    def update_certificate_provider(
        self,
        certificate_provider_name: str,
        *,
        body: (
            CertificateProvidersRequestUpdateCertificateProvider
            | CertificateProvidersRequestUpdateCertificateProviderDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCertificateProviderResponse:
        """Updates a certificate provider. Requires permission to access the UpdateCertificateProvider action.

        Args:
            certificate_provider_name: The name of the certificate provider.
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
            self._with_raw_response.update_certificate_provider(
                certificate_provider_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CertificateProvidersWithRawResponse:
        return self._with_raw_response


class AsyncCertificateProviders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCertificateProvidersWithRawResponse(client, server, auth)

    async def create_certificate_provider(
        self,
        certificate_provider_name: str,
        *,
        body: CertificateProvidersRequest | CertificateProvidersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCertificateProviderResponse:
        """Creates an Amazon Web Services IoT Core certificate provider. You can use Amazon Web Services IoT Core
        certificate provider to customize how to sign a certificate signing request (CSR) in IoT fleet provisioning. For
        more information, see Customizing certificate signing using Amazon Web Services IoT Core certificate provider
        from Amazon Web Services IoT Core Developer Guide. Requires permission to access the CreateCertificateProvider
        action. After you create a certificate provider, the behavior of CreateCertificateFromCsr API for fleet
        provisioning will change and all API calls to CreateCertificateFromCsr will invoke the certificate provider to
        create the certificates. It can take up to a few minutes for this behavior to change after a certificate
        provider is created.

        Args:
            certificate_provider_name: The name of the certificate provider.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_certificate_provider(
                certificate_provider_name, body=body, request_options=request_options
            ),
        )

    async def delete_certificate_provider(
        self, certificate_provider_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a certificate provider. Requires permission to access the DeleteCertificateProvider action. If you
        delete the certificate provider resource, the behavior of CreateCertificateFromCsr will resume, and IoT will
        create certificates signed by IoT from a certificate signing request (CSR).

        Args:
            certificate_provider_name: The name of the certificate provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_certificate_provider(
                certificate_provider_name, request_options=request_options
            ),
        )

    async def describe_certificate_provider(
        self, certificate_provider_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeCertificateProviderResponse:
        """Describes a certificate provider. Requires permission to access the DescribeCertificateProvider action.

        Args:
            certificate_provider_name: The name of the certificate provider.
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
            await self._with_raw_response.describe_certificate_provider(
                certificate_provider_name, request_options=request_options
            ),
        )

    async def list_certificate_providers(
        self,
        *,
        next_token: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCertificateProvidersResponse:
        """Lists all your certificate providers in your Amazon Web Services account. Requires permission to access the
        ListCertificateProviders action.

        Args:
            next_token: The token for the next set of results, or null if there are no more results.
            is_ascending_order: Returns the list of certificate providers in ascending alphabetical order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_certificate_providers(
                next_token=next_token, is_ascending_order=is_ascending_order, request_options=request_options
            ),
        )

    async def update_certificate_provider(
        self,
        certificate_provider_name: str,
        *,
        body: (
            CertificateProvidersRequestUpdateCertificateProvider
            | CertificateProvidersRequestUpdateCertificateProviderDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCertificateProviderResponse:
        """Updates a certificate provider. Requires permission to access the UpdateCertificateProvider action.

        Args:
            certificate_provider_name: The name of the certificate provider.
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
            await self._with_raw_response.update_certificate_provider(
                certificate_provider_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCertificateProvidersWithRawResponse:
        return self._with_raw_response


class CertificateProvidersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_certificate_provider(
        self,
        certificate_provider_name: str,
        *,
        body: CertificateProvidersRequest | CertificateProvidersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCertificateProviderResponse, CreateCertificateProviderErrorBody]:
        """Creates an Amazon Web Services IoT Core certificate provider. You can use Amazon Web Services IoT Core
        certificate provider to customize how to sign a certificate signing request (CSR) in IoT fleet provisioning. For
        more information, see Customizing certificate signing using Amazon Web Services IoT Core certificate provider
        from Amazon Web Services IoT Core Developer Guide. Requires permission to access the CreateCertificateProvider
        action. After you create a certificate provider, the behavior of CreateCertificateFromCsr API for fleet
        provisioning will change and all API calls to CreateCertificateFromCsr will invoke the certificate provider to
        create the certificates. It can take up to a few minutes for this behavior to change after a certificate
        provider is created.

        Args:
            certificate_provider_name: The name of the certificate provider.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/certificate-providers/{certificateProviderName}"),
            path_params=[param[str]("certificateProviderName", certificate_provider_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CertificateProvidersRequest | CertificateProvidersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCertificateProviderResponse],
            error_mapper=create_certificate_provider_error_mapper,
            request_options=request_options,
        )

    def delete_certificate_provider(
        self, certificate_provider_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCertificateProviderErrorBody]:
        """Deletes a certificate provider. Requires permission to access the DeleteCertificateProvider action. If you
        delete the certificate provider resource, the behavior of CreateCertificateFromCsr will resume, and IoT will
        create certificates signed by IoT from a certificate signing request (CSR).

        Args:
            certificate_provider_name: The name of the certificate provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/certificate-providers/{certificateProviderName}"),
            path_params=[param[str]("certificateProviderName", certificate_provider_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_certificate_provider_error_mapper,
            request_options=request_options,
        )

    def describe_certificate_provider(
        self, certificate_provider_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCertificateProviderResponse, DescribeCertificateProviderErrorBody]:
        """Describes a certificate provider. Requires permission to access the DescribeCertificateProvider action.

        Args:
            certificate_provider_name: The name of the certificate provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificate-providers/{certificateProviderName}"),
            path_params=[param[str]("certificateProviderName", certificate_provider_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeCertificateProviderResponse],
            error_mapper=describe_certificate_provider_error_mapper,
            request_options=request_options,
        )

    def list_certificate_providers(
        self,
        *,
        next_token: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCertificateProvidersResponse, ListCertificateProvidersErrorBody]:
        """Lists all your certificate providers in your Amazon Web Services account. Requires permission to access the
        ListCertificateProviders action.

        Args:
            next_token: The token for the next set of results, or null if there are no more results.
            is_ascending_order: Returns the list of certificate providers in ascending alphabetical order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificate-providers"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCertificateProvidersResponse],
            error_mapper=list_certificate_providers_error_mapper,
            request_options=request_options,
        )

    def update_certificate_provider(
        self,
        certificate_provider_name: str,
        *,
        body: (
            CertificateProvidersRequestUpdateCertificateProvider
            | CertificateProvidersRequestUpdateCertificateProviderDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCertificateProviderResponse, UpdateCertificateProviderErrorBody]:
        """Updates a certificate provider. Requires permission to access the UpdateCertificateProvider action.

        Args:
            certificate_provider_name: The name of the certificate provider.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/certificate-providers/{certificateProviderName}"),
            path_params=[param[str]("certificateProviderName", certificate_provider_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CertificateProvidersRequestUpdateCertificateProvider
                    | CertificateProvidersRequestUpdateCertificateProviderDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCertificateProviderResponse],
            error_mapper=update_certificate_provider_error_mapper,
            request_options=request_options,
        )


class AsyncCertificateProvidersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_certificate_provider(
        self,
        certificate_provider_name: str,
        *,
        body: CertificateProvidersRequest | CertificateProvidersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCertificateProviderResponse, CreateCertificateProviderErrorBody]:
        """Creates an Amazon Web Services IoT Core certificate provider. You can use Amazon Web Services IoT Core
        certificate provider to customize how to sign a certificate signing request (CSR) in IoT fleet provisioning. For
        more information, see Customizing certificate signing using Amazon Web Services IoT Core certificate provider
        from Amazon Web Services IoT Core Developer Guide. Requires permission to access the CreateCertificateProvider
        action. After you create a certificate provider, the behavior of CreateCertificateFromCsr API for fleet
        provisioning will change and all API calls to CreateCertificateFromCsr will invoke the certificate provider to
        create the certificates. It can take up to a few minutes for this behavior to change after a certificate
        provider is created.

        Args:
            certificate_provider_name: The name of the certificate provider.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/certificate-providers/{certificateProviderName}"),
            path_params=[param[str]("certificateProviderName", certificate_provider_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CertificateProvidersRequest | CertificateProvidersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCertificateProviderResponse],
            error_mapper=create_certificate_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_certificate_provider(
        self, certificate_provider_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCertificateProviderErrorBody]:
        """Deletes a certificate provider. Requires permission to access the DeleteCertificateProvider action. If you
        delete the certificate provider resource, the behavior of CreateCertificateFromCsr will resume, and IoT will
        create certificates signed by IoT from a certificate signing request (CSR).

        Args:
            certificate_provider_name: The name of the certificate provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/certificate-providers/{certificateProviderName}"),
            path_params=[param[str]("certificateProviderName", certificate_provider_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_certificate_provider_error_mapper,
            request_options=request_options,
        )

    async def describe_certificate_provider(
        self, certificate_provider_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCertificateProviderResponse, DescribeCertificateProviderErrorBody]:
        """Describes a certificate provider. Requires permission to access the DescribeCertificateProvider action.

        Args:
            certificate_provider_name: The name of the certificate provider.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificate-providers/{certificateProviderName}"),
            path_params=[param[str]("certificateProviderName", certificate_provider_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeCertificateProviderResponse],
            error_mapper=describe_certificate_provider_error_mapper,
            request_options=request_options,
        )

    async def list_certificate_providers(
        self,
        *,
        next_token: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCertificateProvidersResponse, ListCertificateProvidersErrorBody]:
        """Lists all your certificate providers in your Amazon Web Services account. Requires permission to access the
        ListCertificateProviders action.

        Args:
            next_token: The token for the next set of results, or null if there are no more results.
            is_ascending_order: Returns the list of certificate providers in ascending alphabetical order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificate-providers"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCertificateProvidersResponse],
            error_mapper=list_certificate_providers_error_mapper,
            request_options=request_options,
        )

    async def update_certificate_provider(
        self,
        certificate_provider_name: str,
        *,
        body: (
            CertificateProvidersRequestUpdateCertificateProvider
            | CertificateProvidersRequestUpdateCertificateProviderDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCertificateProviderResponse, UpdateCertificateProviderErrorBody]:
        """Updates a certificate provider. Requires permission to access the UpdateCertificateProvider action.

        Args:
            certificate_provider_name: The name of the certificate provider.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/certificate-providers/{certificateProviderName}"),
            path_params=[param[str]("certificateProviderName", certificate_provider_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    CertificateProvidersRequestUpdateCertificateProvider
                    | CertificateProvidersRequestUpdateCertificateProviderDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCertificateProviderResponse],
            error_mapper=update_certificate_provider_error_mapper,
            request_options=request_options,
        )
