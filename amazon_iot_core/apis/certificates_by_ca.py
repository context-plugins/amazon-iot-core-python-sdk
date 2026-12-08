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
from ..errors.list_certificates_by_ca_error import ListCertificatesByCaErrorBody, list_certificates_by_ca_error_mapper
from ..models.list_certificates_by_ca_response import ListCertificatesByCaResponse
from ..server.server import Server


class CertificatesByCa:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CertificatesByCaWithRawResponse(client, server, auth)

    def list_certificates_by_ca(
        self,
        ca_certificate_id: str,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCertificatesByCaResponse:
        """List the device certificates signed by the specified CA certificate. Requires permission to access the
        ListCertificatesByCA action.

        Args:
            ca_certificate_id: The ID of the CA certificate. This operation will list all registered device certificate
                that were signed by this CA certificate.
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
            self._with_raw_response.list_certificates_by_ca(
                ca_certificate_id,
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CertificatesByCaWithRawResponse:
        return self._with_raw_response


class AsyncCertificatesByCa:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCertificatesByCaWithRawResponse(client, server, auth)

    async def list_certificates_by_ca(
        self,
        ca_certificate_id: str,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCertificatesByCaResponse:
        """List the device certificates signed by the specified CA certificate. Requires permission to access the
        ListCertificatesByCA action.

        Args:
            ca_certificate_id: The ID of the CA certificate. This operation will list all registered device certificate
                that were signed by this CA certificate.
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
            await self._with_raw_response.list_certificates_by_ca(
                ca_certificate_id,
                page_size=page_size,
                marker=marker,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCertificatesByCaWithRawResponse:
        return self._with_raw_response


class CertificatesByCaWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_certificates_by_ca(
        self,
        ca_certificate_id: str,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCertificatesByCaResponse, ListCertificatesByCaErrorBody]:
        """List the device certificates signed by the specified CA certificate. Requires permission to access the
        ListCertificatesByCA action.

        Args:
            ca_certificate_id: The ID of the CA certificate. This operation will list all registered device certificate
                that were signed by this CA certificate.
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
            url_template=self._server.default("/certificates-by-ca/{caCertificateId}"),
            path_params=[param[str]("caCertificateId", ca_certificate_id)],
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCertificatesByCaResponse],
            error_mapper=list_certificates_by_ca_error_mapper,
            request_options=request_options,
        )


class AsyncCertificatesByCaWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_certificates_by_ca(
        self,
        ca_certificate_id: str,
        *,
        page_size: int | None = None,
        marker: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCertificatesByCaResponse, ListCertificatesByCaErrorBody]:
        """List the device certificates signed by the specified CA certificate. Requires permission to access the
        ListCertificatesByCA action.

        Args:
            ca_certificate_id: The ID of the CA certificate. This operation will list all registered device certificate
                that were signed by this CA certificate.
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
            url_template=self._server.default("/certificates-by-ca/{caCertificateId}"),
            path_params=[param[str]("caCertificateId", ca_certificate_id)],
            query_params=[
                param[int | None]("pageSize", page_size),
                param[str | None]("marker", marker),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCertificatesByCaResponse],
            error_mapper=list_certificates_by_ca_error_mapper,
            request_options=request_options,
        )
