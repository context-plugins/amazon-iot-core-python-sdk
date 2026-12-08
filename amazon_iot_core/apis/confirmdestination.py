from __future__ import annotations

from typing import Any

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.confirm_topic_rule_destination_error import (
    ConfirmTopicRuleDestinationErrorBody,
    confirm_topic_rule_destination_error_mapper,
)
from ..server.server import Server


class Confirmdestination:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConfirmdestinationWithRawResponse(client, server, auth)

    def confirm_topic_rule_destination(
        self, confirmation_token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Confirms a topic rule destination. When you create a rule requiring a destination, IoT sends a confirmation
        message to the endpoint or base address you specify. The message includes a token which you pass back when
        calling ConfirmTopicRuleDestination to confirm that you own or have access to the endpoint. Requires permission
        to access the ConfirmTopicRuleDestination action.

        Args:
            confirmation_token: The token used to confirm ownership or access to the topic rule confirmation URL.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.confirm_topic_rule_destination(confirmation_token, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ConfirmdestinationWithRawResponse:
        return self._with_raw_response


class AsyncConfirmdestination:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConfirmdestinationWithRawResponse(client, server, auth)

    async def confirm_topic_rule_destination(
        self, confirmation_token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Confirms a topic rule destination. When you create a rule requiring a destination, IoT sends a confirmation
        message to the endpoint or base address you specify. The message includes a token which you pass back when
        calling ConfirmTopicRuleDestination to confirm that you own or have access to the endpoint. Requires permission
        to access the ConfirmTopicRuleDestination action.

        Args:
            confirmation_token: The token used to confirm ownership or access to the topic rule confirmation URL.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.confirm_topic_rule_destination(
                confirmation_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfirmdestinationWithRawResponse:
        return self._with_raw_response


class ConfirmdestinationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def confirm_topic_rule_destination(
        self, confirmation_token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ConfirmTopicRuleDestinationErrorBody]:
        """Confirms a topic rule destination. When you create a rule requiring a destination, IoT sends a confirmation
        message to the endpoint or base address you specify. The message includes a token which you pass back when
        calling ConfirmTopicRuleDestination to confirm that you own or have access to the endpoint. Requires permission
        to access the ConfirmTopicRuleDestination action.

        Args:
            confirmation_token: The token used to confirm ownership or access to the topic rule confirmation URL.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/confirmdestination/{confirmationToken+}"),
            path_params=[param[str]("confirmationToken", confirmation_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=confirm_topic_rule_destination_error_mapper,
            request_options=request_options,
        )


class AsyncConfirmdestinationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def confirm_topic_rule_destination(
        self, confirmation_token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ConfirmTopicRuleDestinationErrorBody]:
        """Confirms a topic rule destination. When you create a rule requiring a destination, IoT sends a confirmation
        message to the endpoint or base address you specify. The message includes a token which you pass back when
        calling ConfirmTopicRuleDestination to confirm that you own or have access to the endpoint. Requires permission
        to access the ConfirmTopicRuleDestination action.

        Args:
            confirmation_token: The token used to confirm ownership or access to the topic rule confirmation URL.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/confirmdestination/{confirmationToken+}"),
            path_params=[param[str]("confirmationToken", confirmation_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=confirm_topic_rule_destination_error_mapper,
            request_options=request_options,
        )
