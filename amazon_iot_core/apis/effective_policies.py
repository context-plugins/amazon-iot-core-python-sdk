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
from ..errors.get_effective_policies_error import GetEffectivePoliciesErrorBody, get_effective_policies_error_mapper
from ..models.effective_policies_request import EffectivePoliciesRequest, EffectivePoliciesRequestDict
from ..models.get_effective_policies_response import GetEffectivePoliciesResponse
from ..server.server import Server


class EffectivePolicies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EffectivePoliciesWithRawResponse(client, server, auth)

    def get_effective_policies(
        self,
        *,
        thing_name: str | None = None,
        body: EffectivePoliciesRequest | EffectivePoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetEffectivePoliciesResponse:
        """Gets a list of the policies that have an effect on the authorization behavior of the specified device when it
        connects to the IoT device gateway. Requires permission to access the GetEffectivePolicies action.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_effective_policies(
                thing_name=thing_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EffectivePoliciesWithRawResponse:
        return self._with_raw_response


class AsyncEffectivePolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEffectivePoliciesWithRawResponse(client, server, auth)

    async def get_effective_policies(
        self,
        *,
        thing_name: str | None = None,
        body: EffectivePoliciesRequest | EffectivePoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetEffectivePoliciesResponse:
        """Gets a list of the policies that have an effect on the authorization behavior of the specified device when it
        connects to the IoT device gateway. Requires permission to access the GetEffectivePolicies action.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_effective_policies(
                thing_name=thing_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEffectivePoliciesWithRawResponse:
        return self._with_raw_response


class EffectivePoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_effective_policies(
        self,
        *,
        thing_name: str | None = None,
        body: EffectivePoliciesRequest | EffectivePoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEffectivePoliciesResponse, GetEffectivePoliciesErrorBody]:
        """Gets a list of the policies that have an effect on the authorization behavior of the specified device when it
        connects to the IoT device gateway. Requires permission to access the GetEffectivePolicies action.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/effective-policies"),
            query_params=[param[str | None]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EffectivePoliciesRequest | EffectivePoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEffectivePoliciesResponse],
            error_mapper=get_effective_policies_error_mapper,
            request_options=request_options,
        )


class AsyncEffectivePoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_effective_policies(
        self,
        *,
        thing_name: str | None = None,
        body: EffectivePoliciesRequest | EffectivePoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetEffectivePoliciesResponse, GetEffectivePoliciesErrorBody]:
        """Gets a list of the policies that have an effect on the authorization behavior of the specified device when it
        connects to the IoT device gateway. Requires permission to access the GetEffectivePolicies action.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/effective-policies"),
            query_params=[param[str | None]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EffectivePoliciesRequest | EffectivePoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEffectivePoliciesResponse],
            error_mapper=get_effective_policies_error_mapper,
            request_options=request_options,
        )
