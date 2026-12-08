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
from ..errors.create_network_analyzer_configuration_error import (
    CreateNetworkAnalyzerConfigurationErrorBody,
    create_network_analyzer_configuration_error_mapper,
)
from ..errors.delete_network_analyzer_configuration_error import (
    DeleteNetworkAnalyzerConfigurationErrorBody,
    delete_network_analyzer_configuration_error_mapper,
)
from ..errors.get_network_analyzer_configuration_error import (
    GetNetworkAnalyzerConfigurationErrorBody,
    get_network_analyzer_configuration_error_mapper,
)
from ..errors.list_network_analyzer_configurations_error import (
    ListNetworkAnalyzerConfigurationsErrorBody,
    list_network_analyzer_configurations_error_mapper,
)
from ..errors.update_network_analyzer_configuration_error import (
    UpdateNetworkAnalyzerConfigurationErrorBody,
    update_network_analyzer_configuration_error_mapper,
)
from ..models.create_network_analyzer_configuration_response import CreateNetworkAnalyzerConfigurationResponse
from ..models.get_network_analyzer_configuration_response import GetNetworkAnalyzerConfigurationResponse
from ..models.list_network_analyzer_configurations_response import ListNetworkAnalyzerConfigurationsResponse
from ..models.network_analyzer_configurations_request import (
    NetworkAnalyzerConfigurationsRequest,
    NetworkAnalyzerConfigurationsRequestDict,
)
from ..models.network_analyzer_configurations_request_update_network_analyzer_configuration import (
    NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration,
    NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict,
)
from ..server.server import Server


class NetworkAnalyzerConfigurationsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NetworkAnalyzerConfigurationsApiWithRawResponse(client, server, auth)

    def create_network_analyzer_configuration(
        self,
        *,
        body: NetworkAnalyzerConfigurationsRequest | NetworkAnalyzerConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateNetworkAnalyzerConfigurationResponse:
        """Creates a new network analyzer configuration.

        Args:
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
            self._with_raw_response.create_network_analyzer_configuration(body=body, request_options=request_options)
        )

    def delete_network_analyzer_configuration(
        self, configuration_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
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
            self._with_raw_response.delete_network_analyzer_configuration(
                configuration_name, request_options=request_options
            ),
        )

    def get_network_analyzer_configuration(
        self, configuration_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetNetworkAnalyzerConfigurationResponse:
        """Get network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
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
            self._with_raw_response.get_network_analyzer_configuration(
                configuration_name, request_options=request_options
            ),
        )

    def list_network_analyzer_configurations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListNetworkAnalyzerConfigurationsResponse:
        """Lists the network analyzer configurations.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_network_analyzer_configurations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_network_analyzer_configuration(
        self,
        configuration_name: str,
        *,
        body: (
            NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration
            | NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
            body: The request body.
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
            self._with_raw_response.update_network_analyzer_configuration(
                configuration_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> NetworkAnalyzerConfigurationsApiWithRawResponse:
        return self._with_raw_response


class AsyncNetworkAnalyzerConfigurationsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNetworkAnalyzerConfigurationsApiWithRawResponse(client, server, auth)

    async def create_network_analyzer_configuration(
        self,
        *,
        body: NetworkAnalyzerConfigurationsRequest | NetworkAnalyzerConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateNetworkAnalyzerConfigurationResponse:
        """Creates a new network analyzer configuration.

        Args:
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
            await self._with_raw_response.create_network_analyzer_configuration(
                body=body, request_options=request_options
            ),
        )

    async def delete_network_analyzer_configuration(
        self, configuration_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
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
            await self._with_raw_response.delete_network_analyzer_configuration(
                configuration_name, request_options=request_options
            ),
        )

    async def get_network_analyzer_configuration(
        self, configuration_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetNetworkAnalyzerConfigurationResponse:
        """Get network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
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
            await self._with_raw_response.get_network_analyzer_configuration(
                configuration_name, request_options=request_options
            ),
        )

    async def list_network_analyzer_configurations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListNetworkAnalyzerConfigurationsResponse:
        """Lists the network analyzer configurations.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_network_analyzer_configurations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_network_analyzer_configuration(
        self,
        configuration_name: str,
        *,
        body: (
            NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration
            | NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
            body: The request body.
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
            await self._with_raw_response.update_network_analyzer_configuration(
                configuration_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncNetworkAnalyzerConfigurationsApiWithRawResponse:
        return self._with_raw_response


class NetworkAnalyzerConfigurationsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_network_analyzer_configuration(
        self,
        *,
        body: NetworkAnalyzerConfigurationsRequest | NetworkAnalyzerConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateNetworkAnalyzerConfigurationResponse, CreateNetworkAnalyzerConfigurationErrorBody]:
        """Creates a new network analyzer configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/network-analyzer-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NetworkAnalyzerConfigurationsRequest | NetworkAnalyzerConfigurationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateNetworkAnalyzerConfigurationResponse],
            error_mapper=create_network_analyzer_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_network_analyzer_configuration(
        self, configuration_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteNetworkAnalyzerConfigurationErrorBody]:
        """Deletes a network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/network-analyzer-configurations/{ConfigurationName}"),
            path_params=[param[str]("ConfigurationName", configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_network_analyzer_configuration_error_mapper,
            request_options=request_options,
        )

    def get_network_analyzer_configuration(
        self, configuration_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetNetworkAnalyzerConfigurationResponse, GetNetworkAnalyzerConfigurationErrorBody]:
        """Get network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/network-analyzer-configurations/{ConfigurationName}"),
            path_params=[param[str]("ConfigurationName", configuration_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetNetworkAnalyzerConfigurationResponse],
            error_mapper=get_network_analyzer_configuration_error_mapper,
            request_options=request_options,
        )

    def list_network_analyzer_configurations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkAnalyzerConfigurationsResponse, ListNetworkAnalyzerConfigurationsErrorBody]:
        """Lists the network analyzer configurations.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/network-analyzer-configurations"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListNetworkAnalyzerConfigurationsResponse],
            error_mapper=list_network_analyzer_configurations_error_mapper,
            request_options=request_options,
        )

    def update_network_analyzer_configuration(
        self,
        configuration_name: str,
        *,
        body: (
            NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration
            | NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateNetworkAnalyzerConfigurationErrorBody]:
        """Update network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/network-analyzer-configurations/{ConfigurationName}"),
            path_params=[param[str]("ConfigurationName", configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration
                    | NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_network_analyzer_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncNetworkAnalyzerConfigurationsApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_network_analyzer_configuration(
        self,
        *,
        body: NetworkAnalyzerConfigurationsRequest | NetworkAnalyzerConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateNetworkAnalyzerConfigurationResponse, CreateNetworkAnalyzerConfigurationErrorBody]:
        """Creates a new network analyzer configuration.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/network-analyzer-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[NetworkAnalyzerConfigurationsRequest | NetworkAnalyzerConfigurationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateNetworkAnalyzerConfigurationResponse],
            error_mapper=create_network_analyzer_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_network_analyzer_configuration(
        self, configuration_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteNetworkAnalyzerConfigurationErrorBody]:
        """Deletes a network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/network-analyzer-configurations/{ConfigurationName}"),
            path_params=[param[str]("ConfigurationName", configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_network_analyzer_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_network_analyzer_configuration(
        self, configuration_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetNetworkAnalyzerConfigurationResponse, GetNetworkAnalyzerConfigurationErrorBody]:
        """Get network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/network-analyzer-configurations/{ConfigurationName}"),
            path_params=[param[str]("ConfigurationName", configuration_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetNetworkAnalyzerConfigurationResponse],
            error_mapper=get_network_analyzer_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_network_analyzer_configurations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListNetworkAnalyzerConfigurationsResponse, ListNetworkAnalyzerConfigurationsErrorBody]:
        """Lists the network analyzer configurations.

        Args:
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/network-analyzer-configurations"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListNetworkAnalyzerConfigurationsResponse],
            error_mapper=list_network_analyzer_configurations_error_mapper,
            request_options=request_options,
        )

    async def update_network_analyzer_configuration(
        self,
        configuration_name: str,
        *,
        body: (
            NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration
            | NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateNetworkAnalyzerConfigurationErrorBody]:
        """Update network analyzer configuration.

        Args:
            configuration_name: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/network-analyzer-configurations/{ConfigurationName}"),
            path_params=[param[str]("ConfigurationName", configuration_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration
                    | NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_network_analyzer_configuration_error_mapper,
            request_options=request_options,
        )
