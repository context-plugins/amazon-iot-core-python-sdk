from __future__ import annotations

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
from ..errors.list_policy_principals_error import ListPolicyPrincipalsErrorBody, list_policy_principals_error_mapper
from ..models.list_policy_principals_response import ListPolicyPrincipalsResponse
from ..server.server import Server


class PolicyPrincipals:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyPrincipalsWithRawResponse(client, server, auth)

    def list_policy_principals(
        self,
        x_amzn_iot_policy: str,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListPolicyPrincipalsResponse:
        """Lists the principals associated with the specified policy. Note: This action is deprecated and works as
        expected for backward compatibility, but we won't add enhancements. Use ListTargetsForPolicy instead. Requires
        permission to access the ListPolicyPrincipals action.

        Args:
            x_amzn_iot_policy: The policy name.
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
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
            self._with_raw_response.list_policy_principals(
                x_amzn_iot_policy,
                marker=marker,
                page_size=page_size,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> PolicyPrincipalsWithRawResponse:
        return self._with_raw_response


class AsyncPolicyPrincipals:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyPrincipalsWithRawResponse(client, server, auth)

    async def list_policy_principals(
        self,
        x_amzn_iot_policy: str,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListPolicyPrincipalsResponse:
        """Lists the principals associated with the specified policy. Note: This action is deprecated and works as
        expected for backward compatibility, but we won't add enhancements. Use ListTargetsForPolicy instead. Requires
        permission to access the ListPolicyPrincipals action.

        Args:
            x_amzn_iot_policy: The policy name.
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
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
            await self._with_raw_response.list_policy_principals(
                x_amzn_iot_policy,
                marker=marker,
                page_size=page_size,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPolicyPrincipalsWithRawResponse:
        return self._with_raw_response


class PolicyPrincipalsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_policy_principals(
        self,
        x_amzn_iot_policy: str,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyPrincipalsResponse, ListPolicyPrincipalsErrorBody]:
        """Lists the principals associated with the specified policy. Note: This action is deprecated and works as
        expected for backward compatibility, but we won't add enhancements. Use ListTargetsForPolicy instead. Requires
        permission to access the ListPolicyPrincipals action.

        Args:
            x_amzn_iot_policy: The policy name.
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policy-principals"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            headers=[param[str]("x-amzn-iot-policy", x_amzn_iot_policy)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListPolicyPrincipalsResponse],
            error_mapper=list_policy_principals_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyPrincipalsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_policy_principals(
        self,
        x_amzn_iot_policy: str,
        *,
        marker: str | None = None,
        page_size: int | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListPolicyPrincipalsResponse, ListPolicyPrincipalsErrorBody]:
        """Lists the principals associated with the specified policy. Note: This action is deprecated and works as
        expected for backward compatibility, but we won't add enhancements. Use ListTargetsForPolicy instead. Requires
        permission to access the ListPolicyPrincipals action.

        Args:
            x_amzn_iot_policy: The policy name.
            marker: The marker for the next set of results.
            page_size: The result page size.
            is_ascending_order: Specifies the order for results. If true, the results are returned in ascending creation
                order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/policy-principals"),
            query_params=[
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            headers=[param[str]("x-amzn-iot-policy", x_amzn_iot_policy)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListPolicyPrincipalsResponse],
            error_mapper=list_policy_principals_error_mapper,
            request_options=request_options,
        )
