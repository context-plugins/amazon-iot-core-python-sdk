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
from ..errors.get_position_configuration_error import (
    GetPositionConfigurationErrorBody,
    get_position_configuration_error_mapper,
)
from ..errors.list_position_configurations_error import (
    ListPositionConfigurationsErrorBody,
    list_position_configurations_error_mapper,
)
from ..errors.put_position_configuration_error import (
    PutPositionConfigurationErrorBody,
    put_position_configuration_error_mapper,
)
from ..models.enums.resource_type_variant_unjwsy import ResourceTypeVariantUnjwsyOrStr
from ..models.get_position_configuration_response import GetPositionConfigurationResponse
from ..models.list_position_configurations_response import ListPositionConfigurationsResponse
from ..models.position_configurations_request import PositionConfigurationsRequest, PositionConfigurationsRequestDict
from ..server.server import Server


class PositionConfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PositionConfigurationsWithRawResponse(client, server, auth)

    def get_position_configuration(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeVariantUnjwsyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPositionConfigurationResponse:
        """Get position configuration for a given resource. This action is no longer supported. Calls to retrieve the
        position configuration should use the GetResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used in a position configuration.
            resource_type: Resource type of the resource for which position configuration is retrieved.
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
            self._with_raw_response.get_position_configuration(
                resource_identifier, resource_type, request_options=request_options
            ),
        )

    def list_position_configurations(
        self,
        *,
        resource_type: ResourceTypeVariantUnjwsyOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPositionConfigurationsResponse:
        """List position configurations for a given resource, such as positioning solvers. This action is no longer
        supported. Calls to retrieve position information should use the GetResourcePosition API operation instead.

        Args:
            resource_type: Resource type for which position configurations are listed.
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
            self._with_raw_response.list_position_configurations(
                resource_type=resource_type,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def put_position_configuration(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeVariantUnjwsyOrStr,
        *,
        body: PositionConfigurationsRequest | PositionConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Put position configuration for a given resource. This action is no longer supported. Calls to update the
        position configuration should use the UpdateResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used to update the position configuration.
            resource_type: Resource type of the resource for which you want to update the position configuration.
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
            self._with_raw_response.put_position_configuration(
                resource_identifier, resource_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PositionConfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncPositionConfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPositionConfigurationsWithRawResponse(client, server, auth)

    async def get_position_configuration(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeVariantUnjwsyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPositionConfigurationResponse:
        """Get position configuration for a given resource. This action is no longer supported. Calls to retrieve the
        position configuration should use the GetResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used in a position configuration.
            resource_type: Resource type of the resource for which position configuration is retrieved.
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
            await self._with_raw_response.get_position_configuration(
                resource_identifier, resource_type, request_options=request_options
            ),
        )

    async def list_position_configurations(
        self,
        *,
        resource_type: ResourceTypeVariantUnjwsyOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPositionConfigurationsResponse:
        """List position configurations for a given resource, such as positioning solvers. This action is no longer
        supported. Calls to retrieve position information should use the GetResourcePosition API operation instead.

        Args:
            resource_type: Resource type for which position configurations are listed.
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
            await self._with_raw_response.list_position_configurations(
                resource_type=resource_type,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def put_position_configuration(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeVariantUnjwsyOrStr,
        *,
        body: PositionConfigurationsRequest | PositionConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Put position configuration for a given resource. This action is no longer supported. Calls to update the
        position configuration should use the UpdateResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used to update the position configuration.
            resource_type: Resource type of the resource for which you want to update the position configuration.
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
            await self._with_raw_response.put_position_configuration(
                resource_identifier, resource_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPositionConfigurationsWithRawResponse:
        return self._with_raw_response


class PositionConfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_position_configuration(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeVariantUnjwsyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPositionConfigurationResponse, GetPositionConfigurationErrorBody]:
        """Get position configuration for a given resource. This action is no longer supported. Calls to retrieve the
        position configuration should use the GetResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used in a position configuration.
            resource_type: Resource type of the resource for which position configuration is retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/position-configurations/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeVariantUnjwsyOrStr]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPositionConfigurationResponse],
            error_mapper=get_position_configuration_error_mapper,
            request_options=request_options,
        )

    def list_position_configurations(
        self,
        *,
        resource_type: ResourceTypeVariantUnjwsyOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPositionConfigurationsResponse, ListPositionConfigurationsErrorBody]:
        """List position configurations for a given resource, such as positioning solvers. This action is no longer
        supported. Calls to retrieve position information should use the GetResourcePosition API operation instead.

        Args:
            resource_type: Resource type for which position configurations are listed.
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/position-configurations"),
            query_params=[
                param[ResourceTypeVariantUnjwsyOrStr | None]("resourceType", resource_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPositionConfigurationsResponse],
            error_mapper=list_position_configurations_error_mapper,
            request_options=request_options,
        )

    def put_position_configuration(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeVariantUnjwsyOrStr,
        *,
        body: PositionConfigurationsRequest | PositionConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutPositionConfigurationErrorBody]:
        """Put position configuration for a given resource. This action is no longer supported. Calls to update the
        position configuration should use the UpdateResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used to update the position configuration.
            resource_type: Resource type of the resource for which you want to update the position configuration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/position-configurations/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeVariantUnjwsyOrStr]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PositionConfigurationsRequest | PositionConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=put_position_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncPositionConfigurationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_position_configuration(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeVariantUnjwsyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPositionConfigurationResponse, GetPositionConfigurationErrorBody]:
        """Get position configuration for a given resource. This action is no longer supported. Calls to retrieve the
        position configuration should use the GetResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used in a position configuration.
            resource_type: Resource type of the resource for which position configuration is retrieved.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/position-configurations/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeVariantUnjwsyOrStr]("resourceType", resource_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPositionConfigurationResponse],
            error_mapper=get_position_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_position_configurations(
        self,
        *,
        resource_type: ResourceTypeVariantUnjwsyOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPositionConfigurationsResponse, ListPositionConfigurationsErrorBody]:
        """List position configurations for a given resource, such as positioning solvers. This action is no longer
        supported. Calls to retrieve position information should use the GetResourcePosition API operation instead.

        Args:
            resource_type: Resource type for which position configurations are listed.
            max_results: Value sent with the request.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/position-configurations"),
            query_params=[
                param[ResourceTypeVariantUnjwsyOrStr | None]("resourceType", resource_type),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPositionConfigurationsResponse],
            error_mapper=list_position_configurations_error_mapper,
            request_options=request_options,
        )

    async def put_position_configuration(
        self,
        resource_identifier: str,
        resource_type: ResourceTypeVariantUnjwsyOrStr,
        *,
        body: PositionConfigurationsRequest | PositionConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], PutPositionConfigurationErrorBody]:
        """Put position configuration for a given resource. This action is no longer supported. Calls to update the
        position configuration should use the UpdateResourcePosition API operation instead.

        Args:
            resource_identifier: Resource identifier used to update the position configuration.
            resource_type: Resource type of the resource for which you want to update the position configuration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/position-configurations/{ResourceIdentifier}"),
            path_params=[param[str]("ResourceIdentifier", resource_identifier)],
            query_params=[param[ResourceTypeVariantUnjwsyOrStr]("resourceType", resource_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PositionConfigurationsRequest | PositionConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=put_position_configuration_error_mapper,
            request_options=request_options,
        )
