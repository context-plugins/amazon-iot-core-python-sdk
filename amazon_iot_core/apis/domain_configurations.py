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
from ..errors.create_domain_configuration_error import (
    CreateDomainConfigurationErrorBody,
    create_domain_configuration_error_mapper,
)
from ..errors.delete_domain_configuration_error import (
    DeleteDomainConfigurationErrorBody,
    delete_domain_configuration_error_mapper,
)
from ..errors.describe_domain_configuration_error import (
    DescribeDomainConfigurationErrorBody,
    describe_domain_configuration_error_mapper,
)
from ..errors.list_domain_configurations_error import (
    ListDomainConfigurationsErrorBody,
    list_domain_configurations_error_mapper,
)
from ..errors.update_domain_configuration_error import (
    UpdateDomainConfigurationErrorBody,
    update_domain_configuration_error_mapper,
)
from ..models.create_domain_configuration_response import CreateDomainConfigurationResponse
from ..models.describe_domain_configuration_response import DescribeDomainConfigurationResponse
from ..models.domain_configurations_request import DomainConfigurationsRequest, DomainConfigurationsRequestDict
from ..models.domain_configurations_request_update_domain_configuration import (
    DomainConfigurationsRequestUpdateDomainConfiguration,
    DomainConfigurationsRequestUpdateDomainConfigurationDict,
)
from ..models.enums.service_type_list_domain_configurations import ServiceTypeListDomainConfigurationsOrStr
from ..models.list_domain_configurations_response import ListDomainConfigurationsResponse
from ..models.update_domain_configuration_response import UpdateDomainConfigurationResponse
from ..server.server import Server


class DomainConfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainConfigurationsWithRawResponse(client, server, auth)

    def create_domain_configuration(
        self,
        domain_configuration_name: str,
        *,
        body: DomainConfigurationsRequest | DomainConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDomainConfigurationResponse:
        """Creates a domain configuration. Requires permission to access the CreateDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration. This value must be unique to a region.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException; ThrottlingException
                InternalFailureException LimitExceededException ResourceAlreadyExistsException
                ServiceUnavailableException UnauthorizedException ``error`` is ``CertificateValidationException |
                UnauthorizedException | ResourceAlreadyExistsException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_domain_configuration(
                domain_configuration_name, body=body, request_options=request_options
            ),
        )

    def delete_domain_configuration(
        self, domain_configuration_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified domain configuration. Requires permission to access the DeleteDomainConfiguration
        action.

        Args:
            domain_configuration_name: The name of the domain configuration to be deleted.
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
            self._with_raw_response.delete_domain_configuration(
                domain_configuration_name, request_options=request_options
            ),
        )

    def describe_domain_configuration(
        self, domain_configuration_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDomainConfigurationResponse:
        """Gets summary information about a domain configuration. Requires permission to access the
        DescribeDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration.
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
            self._with_raw_response.describe_domain_configuration(
                domain_configuration_name, request_options=request_options
            ),
        )

    def list_domain_configurations(
        self,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        service_type: ServiceTypeListDomainConfigurationsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainConfigurationsResponse:
        """Gets a list of domain configurations for the user. This list is sorted alphabetically by domain configuration
        name. Requires permission to access the ListDomainConfigurations action.

        Args:
            marker: The marker for the next set of results.
            page_size: The result page size.
            service_type: The type of service delivered by the endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_domain_configurations(
                marker=marker, page_size=page_size, service_type=service_type, request_options=request_options
            ),
        )

    def update_domain_configuration(
        self,
        domain_configuration_name: str,
        *,
        body: (
            DomainConfigurationsRequestUpdateDomainConfiguration
            | DomainConfigurationsRequestUpdateDomainConfigurationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDomainConfigurationResponse:
        """Updates values stored in the domain configuration. Domain configurations for default endpoints can't be
        updated. Requires permission to access the UpdateDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException; ThrottlingException
                InternalFailureException ResourceNotFoundException ServiceUnavailableException UnauthorizedException
                ``error`` is ``CertificateValidationException | UnauthorizedException | ResourceNotFoundException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_domain_configuration(
                domain_configuration_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainConfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncDomainConfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainConfigurationsWithRawResponse(client, server, auth)

    async def create_domain_configuration(
        self,
        domain_configuration_name: str,
        *,
        body: DomainConfigurationsRequest | DomainConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDomainConfigurationResponse:
        """Creates a domain configuration. Requires permission to access the CreateDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration. This value must be unique to a region.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException; ThrottlingException
                InternalFailureException LimitExceededException ResourceAlreadyExistsException
                ServiceUnavailableException UnauthorizedException ``error`` is ``CertificateValidationException |
                UnauthorizedException | ResourceAlreadyExistsException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_domain_configuration(
                domain_configuration_name, body=body, request_options=request_options
            ),
        )

    async def delete_domain_configuration(
        self, domain_configuration_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified domain configuration. Requires permission to access the DeleteDomainConfiguration
        action.

        Args:
            domain_configuration_name: The name of the domain configuration to be deleted.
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
            await self._with_raw_response.delete_domain_configuration(
                domain_configuration_name, request_options=request_options
            ),
        )

    async def describe_domain_configuration(
        self, domain_configuration_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDomainConfigurationResponse:
        """Gets summary information about a domain configuration. Requires permission to access the
        DescribeDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration.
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
            await self._with_raw_response.describe_domain_configuration(
                domain_configuration_name, request_options=request_options
            ),
        )

    async def list_domain_configurations(
        self,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        service_type: ServiceTypeListDomainConfigurationsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainConfigurationsResponse:
        """Gets a list of domain configurations for the user. This list is sorted alphabetically by domain configuration
        name. Requires permission to access the ListDomainConfigurations action.

        Args:
            marker: The marker for the next set of results.
            page_size: The result page size.
            service_type: The type of service delivered by the endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_domain_configurations(
                marker=marker, page_size=page_size, service_type=service_type, request_options=request_options
            ),
        )

    async def update_domain_configuration(
        self,
        domain_configuration_name: str,
        *,
        body: (
            DomainConfigurationsRequestUpdateDomainConfiguration
            | DomainConfigurationsRequestUpdateDomainConfigurationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDomainConfigurationResponse:
        """Updates values stored in the domain configuration. Domain configurations for default endpoints can't be
        updated. Requires permission to access the UpdateDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CertificateValidationException; InvalidRequestException; ThrottlingException
                InternalFailureException ResourceNotFoundException ServiceUnavailableException UnauthorizedException
                ``error`` is ``CertificateValidationException | UnauthorizedException | ResourceNotFoundException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_domain_configuration(
                domain_configuration_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainConfigurationsWithRawResponse:
        return self._with_raw_response


class DomainConfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain_configuration(
        self,
        domain_configuration_name: str,
        *,
        body: DomainConfigurationsRequest | DomainConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainConfigurationResponse, CreateDomainConfigurationErrorBody]:
        """Creates a domain configuration. Requires permission to access the CreateDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration. This value must be unique to a region.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/domainConfigurations/{domainConfigurationName}"),
            path_params=[param[str]("domainConfigurationName", domain_configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainConfigurationsRequest | DomainConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDomainConfigurationResponse],
            error_mapper=create_domain_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_domain_configuration(
        self, domain_configuration_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDomainConfigurationErrorBody]:
        """Deletes the specified domain configuration. Requires permission to access the DeleteDomainConfiguration
        action.

        Args:
            domain_configuration_name: The name of the domain configuration to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/domainConfigurations/{domainConfigurationName}"),
            path_params=[param[str]("domainConfigurationName", domain_configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_domain_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_domain_configuration(
        self, domain_configuration_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainConfigurationResponse, DescribeDomainConfigurationErrorBody]:
        """Gets summary information about a domain configuration. Requires permission to access the
        DescribeDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainConfigurations/{domainConfigurationName}"),
            path_params=[param[str]("domainConfigurationName", domain_configuration_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDomainConfigurationResponse],
            error_mapper=describe_domain_configuration_error_mapper,
            request_options=request_options,
        )

    def list_domain_configurations(
        self,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        service_type: ServiceTypeListDomainConfigurationsOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainConfigurationsResponse, ListDomainConfigurationsErrorBody]:
        """Gets a list of domain configurations for the user. This list is sorted alphabetically by domain configuration
        name. Requires permission to access the ListDomainConfigurations action.

        Args:
            marker: The marker for the next set of results.
            page_size: The result page size.
            service_type: The type of service delivered by the endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainConfigurations"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[ServiceTypeListDomainConfigurationsOrStr | None]("serviceType", service_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainConfigurationsResponse],
            error_mapper=list_domain_configurations_error_mapper,
            request_options=request_options,
        )

    def update_domain_configuration(
        self,
        domain_configuration_name: str,
        *,
        body: (
            DomainConfigurationsRequestUpdateDomainConfiguration
            | DomainConfigurationsRequestUpdateDomainConfigurationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainConfigurationResponse, UpdateDomainConfigurationErrorBody]:
        """Updates values stored in the domain configuration. Domain configurations for default endpoints can't be
        updated. Requires permission to access the UpdateDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/domainConfigurations/{domainConfigurationName}"),
            path_params=[param[str]("domainConfigurationName", domain_configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainConfigurationsRequestUpdateDomainConfiguration
                    | DomainConfigurationsRequestUpdateDomainConfigurationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDomainConfigurationResponse],
            error_mapper=update_domain_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncDomainConfigurationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain_configuration(
        self,
        domain_configuration_name: str,
        *,
        body: DomainConfigurationsRequest | DomainConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainConfigurationResponse, CreateDomainConfigurationErrorBody]:
        """Creates a domain configuration. Requires permission to access the CreateDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration. This value must be unique to a region.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/domainConfigurations/{domainConfigurationName}"),
            path_params=[param[str]("domainConfigurationName", domain_configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainConfigurationsRequest | DomainConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDomainConfigurationResponse],
            error_mapper=create_domain_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_configuration(
        self, domain_configuration_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDomainConfigurationErrorBody]:
        """Deletes the specified domain configuration. Requires permission to access the DeleteDomainConfiguration
        action.

        Args:
            domain_configuration_name: The name of the domain configuration to be deleted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/domainConfigurations/{domainConfigurationName}"),
            path_params=[param[str]("domainConfigurationName", domain_configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_domain_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_domain_configuration(
        self, domain_configuration_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDomainConfigurationResponse, DescribeDomainConfigurationErrorBody]:
        """Gets summary information about a domain configuration. Requires permission to access the
        DescribeDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainConfigurations/{domainConfigurationName}"),
            path_params=[param[str]("domainConfigurationName", domain_configuration_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDomainConfigurationResponse],
            error_mapper=describe_domain_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_domain_configurations(
        self,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        service_type: ServiceTypeListDomainConfigurationsOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainConfigurationsResponse, ListDomainConfigurationsErrorBody]:
        """Gets a list of domain configurations for the user. This list is sorted alphabetically by domain configuration
        name. Requires permission to access the ListDomainConfigurations action.

        Args:
            marker: The marker for the next set of results.
            page_size: The result page size.
            service_type: The type of service delivered by the endpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/domainConfigurations"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[ServiceTypeListDomainConfigurationsOrStr | None]("serviceType", service_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainConfigurationsResponse],
            error_mapper=list_domain_configurations_error_mapper,
            request_options=request_options,
        )

    async def update_domain_configuration(
        self,
        domain_configuration_name: str,
        *,
        body: (
            DomainConfigurationsRequestUpdateDomainConfiguration
            | DomainConfigurationsRequestUpdateDomainConfigurationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainConfigurationResponse, UpdateDomainConfigurationErrorBody]:
        """Updates values stored in the domain configuration. Domain configurations for default endpoints can't be
        updated. Requires permission to access the UpdateDomainConfiguration action.

        Args:
            domain_configuration_name: The name of the domain configuration to be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/domainConfigurations/{domainConfigurationName}"),
            path_params=[param[str]("domainConfigurationName", domain_configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainConfigurationsRequestUpdateDomainConfiguration
                    | DomainConfigurationsRequestUpdateDomainConfigurationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDomainConfigurationResponse],
            error_mapper=update_domain_configuration_error_mapper,
            request_options=request_options,
        )
