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
from ..errors.describe_event_configurations_error import (
    DescribeEventConfigurationsErrorBody,
    describe_event_configurations_error_mapper,
)
from ..errors.get_resource_event_configuration_error import (
    GetResourceEventConfigurationErrorBody,
    get_resource_event_configuration_error_mapper,
)
from ..errors.update_event_configurations_error import (
    UpdateEventConfigurationsErrorBody,
    update_event_configurations_error_mapper,
)
from ..errors.update_resource_event_configuration_error import (
    UpdateResourceEventConfigurationErrorBody,
    update_resource_event_configuration_error_mapper,
)
from ..models.describe_event_configurations_response import DescribeEventConfigurationsResponse
from ..models.enums.identifier_type import IdentifierTypeOrStr
from ..models.enums.partner_type import PartnerTypeOrStr
from ..models.event_configurations_request import EventConfigurationsRequest, EventConfigurationsRequestDict
from ..models.get_resource_event_configuration_response import (
    GetResourceEventConfigurationResponse,
    GetResourceEventConfigurationResponseDict,
)
from ..server.server import Server


class EventConfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventConfigurationsWithRawResponse(client, server, auth)

    def describe_event_configurations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeEventConfigurationsResponse:
        """Describes event configurations. Requires permission to access the DescribeEventConfigurations action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException ThrottlingException ``error`` is ``ThrottlingException |
                InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.describe_event_configurations(request_options=request_options))

    def get_resource_event_configuration(
        self,
        identifier: str,
        identifier_type: IdentifierTypeOrStr,
        *,
        partner_type: PartnerTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetResourceEventConfigurationResponse:
        """Get the event configuration for a particular resource identifier.

        Args:
            identifier: Resource identifier to opt in for event messaging.
            identifier_type: Identifier type of the particular resource identifier for event configuration.
            partner_type: Partner type of the resource if the identifier type is PartnerAccountId.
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
            self._with_raw_response.get_resource_event_configuration(
                identifier, identifier_type, partner_type=partner_type, request_options=request_options
            ),
        )

    def update_event_configurations(
        self,
        *,
        body: EventConfigurationsRequest | EventConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the event configurations. Requires permission to access the UpdateEventConfigurations action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.update_event_configurations(body=body, request_options=request_options))

    def update_resource_event_configuration(
        self,
        identifier: str,
        identifier_type: IdentifierTypeOrStr,
        *,
        partner_type: PartnerTypeOrStr | None = None,
        body: GetResourceEventConfigurationResponse | GetResourceEventConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the event configuration for a particular resource identifier.

        Args:
            identifier: Resource identifier to opt in for event messaging.
            identifier_type: Identifier type of the particular resource identifier for event configuration.
            partner_type: Partner type of the resource if the identifier type is PartnerAccountId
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
            self._with_raw_response.update_resource_event_configuration(
                identifier, identifier_type, partner_type=partner_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EventConfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncEventConfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventConfigurationsWithRawResponse(client, server, auth)

    async def describe_event_configurations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeEventConfigurationsResponse:
        """Describes event configurations. Requires permission to access the DescribeEventConfigurations action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException ThrottlingException ``error`` is ``ThrottlingException |
                InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.describe_event_configurations(request_options=request_options))

    async def get_resource_event_configuration(
        self,
        identifier: str,
        identifier_type: IdentifierTypeOrStr,
        *,
        partner_type: PartnerTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetResourceEventConfigurationResponse:
        """Get the event configuration for a particular resource identifier.

        Args:
            identifier: Resource identifier to opt in for event messaging.
            identifier_type: Identifier type of the particular resource identifier for event configuration.
            partner_type: Partner type of the resource if the identifier type is PartnerAccountId.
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
            await self._with_raw_response.get_resource_event_configuration(
                identifier, identifier_type, partner_type=partner_type, request_options=request_options
            ),
        )

    async def update_event_configurations(
        self,
        *,
        body: EventConfigurationsRequest | EventConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the event configurations. Requires permission to access the UpdateEventConfigurations action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_event_configurations(body=body, request_options=request_options)
        )

    async def update_resource_event_configuration(
        self,
        identifier: str,
        identifier_type: IdentifierTypeOrStr,
        *,
        partner_type: PartnerTypeOrStr | None = None,
        body: GetResourceEventConfigurationResponse | GetResourceEventConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update the event configuration for a particular resource identifier.

        Args:
            identifier: Resource identifier to opt in for event messaging.
            identifier_type: Identifier type of the particular resource identifier for event configuration.
            partner_type: Partner type of the resource if the identifier type is PartnerAccountId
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
            await self._with_raw_response.update_resource_event_configuration(
                identifier, identifier_type, partner_type=partner_type, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEventConfigurationsWithRawResponse:
        return self._with_raw_response


class EventConfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_event_configurations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEventConfigurationsResponse, DescribeEventConfigurationsErrorBody]:
        """Describes event configurations. Requires permission to access the DescribeEventConfigurations action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/event-configurations"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeEventConfigurationsResponse],
            error_mapper=describe_event_configurations_error_mapper,
            request_options=request_options,
        )

    def get_resource_event_configuration(
        self,
        identifier: str,
        identifier_type: IdentifierTypeOrStr,
        *,
        partner_type: PartnerTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceEventConfigurationResponse, GetResourceEventConfigurationErrorBody]:
        """Get the event configuration for a particular resource identifier.

        Args:
            identifier: Resource identifier to opt in for event messaging.
            identifier_type: Identifier type of the particular resource identifier for event configuration.
            partner_type: Partner type of the resource if the identifier type is PartnerAccountId.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/event-configurations/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[
                param[IdentifierTypeOrStr]("identifierType", identifier_type),
                param[PartnerTypeOrStr | None]("partnerType", partner_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourceEventConfigurationResponse],
            error_mapper=get_resource_event_configuration_error_mapper,
            request_options=request_options,
        )

    def update_event_configurations(
        self,
        *,
        body: EventConfigurationsRequest | EventConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEventConfigurationsErrorBody]:
        """Updates the event configurations. Requires permission to access the UpdateEventConfigurations action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/event-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventConfigurationsRequest | EventConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_event_configurations_error_mapper,
            request_options=request_options,
        )

    def update_resource_event_configuration(
        self,
        identifier: str,
        identifier_type: IdentifierTypeOrStr,
        *,
        partner_type: PartnerTypeOrStr | None = None,
        body: GetResourceEventConfigurationResponse | GetResourceEventConfigurationResponseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourceEventConfigurationErrorBody]:
        """Update the event configuration for a particular resource identifier.

        Args:
            identifier: Resource identifier to opt in for event messaging.
            identifier_type: Identifier type of the particular resource identifier for event configuration.
            partner_type: Partner type of the resource if the identifier type is PartnerAccountId
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/event-configurations/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[
                param[IdentifierTypeOrStr]("identifierType", identifier_type),
                param[PartnerTypeOrStr | None]("partnerType", partner_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetResourceEventConfigurationResponse | GetResourceEventConfigurationResponseDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_resource_event_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncEventConfigurationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_event_configurations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEventConfigurationsResponse, DescribeEventConfigurationsErrorBody]:
        """Describes event configurations. Requires permission to access the DescribeEventConfigurations action.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/event-configurations"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeEventConfigurationsResponse],
            error_mapper=describe_event_configurations_error_mapper,
            request_options=request_options,
        )

    async def get_resource_event_configuration(
        self,
        identifier: str,
        identifier_type: IdentifierTypeOrStr,
        *,
        partner_type: PartnerTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceEventConfigurationResponse, GetResourceEventConfigurationErrorBody]:
        """Get the event configuration for a particular resource identifier.

        Args:
            identifier: Resource identifier to opt in for event messaging.
            identifier_type: Identifier type of the particular resource identifier for event configuration.
            partner_type: Partner type of the resource if the identifier type is PartnerAccountId.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/event-configurations/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[
                param[IdentifierTypeOrStr]("identifierType", identifier_type),
                param[PartnerTypeOrStr | None]("partnerType", partner_type),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourceEventConfigurationResponse],
            error_mapper=get_resource_event_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_event_configurations(
        self,
        *,
        body: EventConfigurationsRequest | EventConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateEventConfigurationsErrorBody]:
        """Updates the event configurations. Requires permission to access the UpdateEventConfigurations action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/event-configurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventConfigurationsRequest | EventConfigurationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_event_configurations_error_mapper,
            request_options=request_options,
        )

    async def update_resource_event_configuration(
        self,
        identifier: str,
        identifier_type: IdentifierTypeOrStr,
        *,
        partner_type: PartnerTypeOrStr | None = None,
        body: GetResourceEventConfigurationResponse | GetResourceEventConfigurationResponseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourceEventConfigurationErrorBody]:
        """Update the event configuration for a particular resource identifier.

        Args:
            identifier: Resource identifier to opt in for event messaging.
            identifier_type: Identifier type of the particular resource identifier for event configuration.
            partner_type: Partner type of the resource if the identifier type is PartnerAccountId
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/event-configurations/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[
                param[IdentifierTypeOrStr]("identifierType", identifier_type),
                param[PartnerTypeOrStr | None]("partnerType", partner_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetResourceEventConfigurationResponse | GetResourceEventConfigurationResponseDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_resource_event_configuration_error_mapper,
            request_options=request_options,
        )
