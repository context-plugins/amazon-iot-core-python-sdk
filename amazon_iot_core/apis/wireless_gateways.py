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
from ..errors.create_wireless_gateway_error import CreateWirelessGatewayErrorBody, create_wireless_gateway_error_mapper
from ..errors.delete_wireless_gateway_error import DeleteWirelessGatewayErrorBody, delete_wireless_gateway_error_mapper
from ..errors.get_wireless_gateway_error import GetWirelessGatewayErrorBody, get_wireless_gateway_error_mapper
from ..errors.list_wireless_gateways_error import ListWirelessGatewaysErrorBody, list_wireless_gateways_error_mapper
from ..errors.update_wireless_gateway_error import UpdateWirelessGatewayErrorBody, update_wireless_gateway_error_mapper
from ..models.create_wireless_gateway_response import CreateWirelessGatewayResponse
from ..models.enums.identifier_type_aws_io_t_wireless_gateways_api import IdentifierTypeAwsIoTWirelessGatewaysApiOrStr
from ..models.get_wireless_gateway_response import GetWirelessGatewayResponse
from ..models.list_wireless_gateways_response import ListWirelessGatewaysResponse
from ..models.wireless_gateways_request import WirelessGatewaysRequest, WirelessGatewaysRequestDict
from ..models.wireless_gateways_request_update_wireless_gateway import (
    WirelessGatewaysRequestUpdateWirelessGateway,
    WirelessGatewaysRequestUpdateWirelessGatewayDict,
)
from ..server.server import Server


class WirelessGateways:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WirelessGatewaysWithRawResponse(client, server, auth)

    def create_wireless_gateway(
        self,
        *,
        body: WirelessGatewaysRequest | WirelessGatewaysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWirelessGatewayResponse:
        """Provisions a wireless gateway. When provisioning a wireless gateway, you might run into duplication errors
        for the following reasons. If you specify a GatewayEui value that already exists. If you used a
        ClientRequestToken with the same parameters within the last 10 minutes. To avoid this error, make sure that you
        use unique identifiers and parameters for each request within the specified time period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessConflictException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_wireless_gateway(body=body, request_options=request_options))

    def delete_wireless_gateway(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a wireless gateway. When deleting a wireless gateway, you might run into duplication errors for the
        following reasons. If you specify a GatewayEui value that already exists. If you used a ClientRequestToken with
        the same parameters within the last 10 minutes. To avoid this error, make sure that you use unique identifiers
        and parameters for each request within the specified time period.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_wireless_gateway(id_, request_options=request_options))

    def get_wireless_gateway(
        self,
        identifier: str,
        identifier_type: IdentifierTypeAwsIoTWirelessGatewaysApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetWirelessGatewayResponse:
        """Gets information about a wireless gateway.

        Args:
            identifier: The identifier of the wireless gateway to get.
            identifier_type: The type of identifier used in identifier.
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
            self._with_raw_response.get_wireless_gateway(identifier, identifier_type, request_options=request_options)
        )

    def list_wireless_gateways(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWirelessGatewaysResponse:
        """Lists the wireless gateways registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_wireless_gateways(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_wireless_gateway(
        self,
        id_: str,
        *,
        body: (
            WirelessGatewaysRequestUpdateWirelessGateway | WirelessGatewaysRequestUpdateWirelessGatewayDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a wireless gateway.

        Args:
            id_: The ID of the resource to update.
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
        return unwrap(self._with_raw_response.update_wireless_gateway(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> WirelessGatewaysWithRawResponse:
        return self._with_raw_response


class AsyncWirelessGateways:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWirelessGatewaysWithRawResponse(client, server, auth)

    async def create_wireless_gateway(
        self,
        *,
        body: WirelessGatewaysRequest | WirelessGatewaysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWirelessGatewayResponse:
        """Provisions a wireless gateway. When provisioning a wireless gateway, you might run into duplication errors
        for the following reasons. If you specify a GatewayEui value that already exists. If you used a
        ClientRequestToken with the same parameters within the last 10 minutes. To avoid this error, make sure that you
        use unique identifiers and parameters for each request within the specified time period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessConflictException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_wireless_gateway(body=body, request_options=request_options))

    async def delete_wireless_gateway(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a wireless gateway. When deleting a wireless gateway, you might run into duplication errors for the
        following reasons. If you specify a GatewayEui value that already exists. If you used a ClientRequestToken with
        the same parameters within the last 10 minutes. To avoid this error, make sure that you use unique identifiers
        and parameters for each request within the specified time period.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_wireless_gateway(id_, request_options=request_options))

    async def get_wireless_gateway(
        self,
        identifier: str,
        identifier_type: IdentifierTypeAwsIoTWirelessGatewaysApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetWirelessGatewayResponse:
        """Gets information about a wireless gateway.

        Args:
            identifier: The identifier of the wireless gateway to get.
            identifier_type: The type of identifier used in identifier.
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
            await self._with_raw_response.get_wireless_gateway(
                identifier, identifier_type, request_options=request_options
            ),
        )

    async def list_wireless_gateways(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWirelessGatewaysResponse:
        """Lists the wireless gateways registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ApiIotwirelessValidationException | AccessDeniedException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_wireless_gateways(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_wireless_gateway(
        self,
        id_: str,
        *,
        body: (
            WirelessGatewaysRequestUpdateWirelessGateway | WirelessGatewaysRequestUpdateWirelessGatewayDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a wireless gateway.

        Args:
            id_: The ID of the resource to update.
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
            await self._with_raw_response.update_wireless_gateway(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncWirelessGatewaysWithRawResponse:
        return self._with_raw_response


class WirelessGatewaysWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_wireless_gateway(
        self,
        *,
        body: WirelessGatewaysRequest | WirelessGatewaysRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWirelessGatewayResponse, CreateWirelessGatewayErrorBody]:
        """Provisions a wireless gateway. When provisioning a wireless gateway, you might run into duplication errors
        for the following reasons. If you specify a GatewayEui value that already exists. If you used a
        ClientRequestToken with the same parameters within the last 10 minutes. To avoid this error, make sure that you
        use unique identifiers and parameters for each request within the specified time period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-gateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewaysRequest | WirelessGatewaysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWirelessGatewayResponse],
            error_mapper=create_wireless_gateway_error_mapper,
            request_options=request_options,
        )

    def delete_wireless_gateway(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessGatewayErrorBody]:
        """Deletes a wireless gateway. When deleting a wireless gateway, you might run into duplication errors for the
        following reasons. If you specify a GatewayEui value that already exists. If you used a ClientRequestToken with
        the same parameters within the last 10 minutes. To avoid this error, make sure that you use unique identifiers
        and parameters for each request within the specified time period.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateways/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_gateway_error_mapper,
            request_options=request_options,
        )

    def get_wireless_gateway(
        self,
        identifier: str,
        identifier_type: IdentifierTypeAwsIoTWirelessGatewaysApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWirelessGatewayResponse, GetWirelessGatewayErrorBody]:
        """Gets information about a wireless gateway.

        Args:
            identifier: The identifier of the wireless gateway to get.
            identifier_type: The type of identifier used in identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[param[IdentifierTypeAwsIoTWirelessGatewaysApiOrStr]("identifierType", identifier_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWirelessGatewayResponse],
            error_mapper=get_wireless_gateway_error_mapper,
            request_options=request_options,
        )

    def list_wireless_gateways(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessGatewaysResponse, ListWirelessGatewaysErrorBody]:
        """Lists the wireless gateways registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWirelessGatewaysResponse],
            error_mapper=list_wireless_gateways_error_mapper,
            request_options=request_options,
        )

    def update_wireless_gateway(
        self,
        id_: str,
        *,
        body: (
            WirelessGatewaysRequestUpdateWirelessGateway | WirelessGatewaysRequestUpdateWirelessGatewayDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWirelessGatewayErrorBody]:
        """Updates properties of a wireless gateway.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/wireless-gateways/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                WirelessGatewaysRequestUpdateWirelessGateway | WirelessGatewaysRequestUpdateWirelessGatewayDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_wireless_gateway_error_mapper,
            request_options=request_options,
        )


class AsyncWirelessGatewaysWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_wireless_gateway(
        self,
        *,
        body: WirelessGatewaysRequest | WirelessGatewaysRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWirelessGatewayResponse, CreateWirelessGatewayErrorBody]:
        """Provisions a wireless gateway. When provisioning a wireless gateway, you might run into duplication errors
        for the following reasons. If you specify a GatewayEui value that already exists. If you used a
        ClientRequestToken with the same parameters within the last 10 minutes. To avoid this error, make sure that you
        use unique identifiers and parameters for each request within the specified time period.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/wireless-gateways"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WirelessGatewaysRequest | WirelessGatewaysRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWirelessGatewayResponse],
            error_mapper=create_wireless_gateway_error_mapper,
            request_options=request_options,
        )

    async def delete_wireless_gateway(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWirelessGatewayErrorBody]:
        """Deletes a wireless gateway. When deleting a wireless gateway, you might run into duplication errors for the
        following reasons. If you specify a GatewayEui value that already exists. If you used a ClientRequestToken with
        the same parameters within the last 10 minutes. To avoid this error, make sure that you use unique identifiers
        and parameters for each request within the specified time period.

        Args:
            id_: The ID of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/wireless-gateways/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_wireless_gateway_error_mapper,
            request_options=request_options,
        )

    async def get_wireless_gateway(
        self,
        identifier: str,
        identifier_type: IdentifierTypeAwsIoTWirelessGatewaysApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetWirelessGatewayResponse, GetWirelessGatewayErrorBody]:
        """Gets information about a wireless gateway.

        Args:
            identifier: The identifier of the wireless gateway to get.
            identifier_type: The type of identifier used in identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways/{Identifier}"),
            path_params=[param[str]("Identifier", identifier)],
            query_params=[param[IdentifierTypeAwsIoTWirelessGatewaysApiOrStr]("identifierType", identifier_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWirelessGatewayResponse],
            error_mapper=get_wireless_gateway_error_mapper,
            request_options=request_options,
        )

    async def list_wireless_gateways(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWirelessGatewaysResponse, ListWirelessGatewaysErrorBody]:
        """Lists the wireless gateways registered to your AWS account.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/wireless-gateways"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWirelessGatewaysResponse],
            error_mapper=list_wireless_gateways_error_mapper,
            request_options=request_options,
        )

    async def update_wireless_gateway(
        self,
        id_: str,
        *,
        body: (
            WirelessGatewaysRequestUpdateWirelessGateway | WirelessGatewaysRequestUpdateWirelessGatewayDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWirelessGatewayErrorBody]:
        """Updates properties of a wireless gateway.

        Args:
            id_: The ID of the resource to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/wireless-gateways/{Id}"),
            path_params=[param[str]("Id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                WirelessGatewaysRequestUpdateWirelessGateway | WirelessGatewaysRequestUpdateWirelessGatewayDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_wireless_gateway_error_mapper,
            request_options=request_options,
        )
