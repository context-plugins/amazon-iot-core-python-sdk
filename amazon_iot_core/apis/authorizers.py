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
from ..errors.list_authorizers2_error import ListAuthorizers2ErrorBody, list_authorizers2_error_mapper
from ..models.enums.status_list_authorizers import StatusListAuthorizersOrStr
from ..models.list_authorizers_response import ListAuthorizersResponse
from ..server.server import Server


class Authorizers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AuthorizersWithRawResponse(client, server, auth)

    def list_authorizers2(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        status: StatusListAuthorizersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAuthorizersResponse:
        """Lists the authorizers registered in your account. Requires permission to access the ListAuthorizers action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of authorizers in ascending alphabetical order.
            status: The status of the list authorizers request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_authorizers2(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                status=status,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AuthorizersWithRawResponse:
        return self._with_raw_response


class AsyncAuthorizers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAuthorizersWithRawResponse(client, server, auth)

    async def list_authorizers2(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        status: StatusListAuthorizersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAuthorizersResponse:
        """Lists the authorizers registered in your account. Requires permission to access the ListAuthorizers action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of authorizers in ascending alphabetical order.
            status: The status of the list authorizers request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_authorizers2(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                status=status,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAuthorizersWithRawResponse:
        return self._with_raw_response


class AuthorizersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_authorizers2(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        status: StatusListAuthorizersOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuthorizersResponse, ListAuthorizers2ErrorBody]:
        """Lists the authorizers registered in your account. Requires permission to access the ListAuthorizers action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of authorizers in ascending alphabetical order.
            status: The status of the list authorizers request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/authorizers"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
                param[StatusListAuthorizersOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAuthorizersResponse],
            error_mapper=list_authorizers2_error_mapper,
            request_options=request_options,
        )


class AsyncAuthorizersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_authorizers2(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        status: StatusListAuthorizersOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAuthorizersResponse, ListAuthorizers2ErrorBody]:
        """Lists the authorizers registered in your account. Requires permission to access the ListAuthorizers action.

        Args:
            page_size: The maximum number of results to return at one time.
            marker: A marker used to get the next set of results.
            is_ascending_order: Return the list of authorizers in ascending alphabetical order.
            status: The status of the list authorizers request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/authorizers"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
                param[StatusListAuthorizersOrStr | None]("status", status),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAuthorizersResponse],
            error_mapper=list_authorizers2_error_mapper,
            request_options=request_options,
        )
