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
from ..errors.list_outgoing_certificates_error import (
    ListOutgoingCertificatesErrorBody,
    list_outgoing_certificates_error_mapper,
)
from ..models.list_outgoing_certificates_response import ListOutgoingCertificatesResponse
from ..server.server import Server


class CertificatesOutGoing:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CertificatesOutGoingWithRawResponse(client, server, auth)

    def list_outgoing_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListOutgoingCertificatesResponse:
        """Lists certificates that are being transferred but not yet accepted. Requires permission to access the
        ListOutgoingCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_outgoing_certificates(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CertificatesOutGoingWithRawResponse:
        return self._with_raw_response


class AsyncCertificatesOutGoing:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCertificatesOutGoingWithRawResponse(client, server, auth)

    async def list_outgoing_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListOutgoingCertificatesResponse:
        """Lists certificates that are being transferred but not yet accepted. Requires permission to access the
        ListOutgoingCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_outgoing_certificates(
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCertificatesOutGoingWithRawResponse:
        return self._with_raw_response


class CertificatesOutGoingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_outgoing_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOutgoingCertificatesResponse, ListOutgoingCertificatesErrorBody]:
        """Lists certificates that are being transferred but not yet accepted. Requires permission to access the
        ListOutgoingCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificates-out-going"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListOutgoingCertificatesResponse],
            error_mapper=list_outgoing_certificates_error_mapper,
            request_options=request_options,
        )


class AsyncCertificatesOutGoingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_outgoing_certificates(
        self,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListOutgoingCertificatesResponse, ListOutgoingCertificatesErrorBody]:
        """Lists certificates that are being transferred but not yet accepted. Requires permission to access the
        ListOutgoingCertificates action.

        Args:
            page_size: The result page size.
            marker: The marker for the next set of results.
            is_ascending_order: Specifies the order for results. If True, the results are returned in ascending order,
                based on the creation date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/certificates-out-going"),
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListOutgoingCertificatesResponse],
            error_mapper=list_outgoing_certificates_error_mapper,
            request_options=request_options,
        )
