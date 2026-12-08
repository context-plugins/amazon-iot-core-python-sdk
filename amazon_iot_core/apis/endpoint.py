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
from ..errors.describe_endpoint_error import DescribeEndpointErrorBody, describe_endpoint_error_mapper
from ..models.describe_endpoint_response import DescribeEndpointResponse
from ..server.server import Server


class Endpoint:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EndpointWithRawResponse(client, server, auth)

    def describe_endpoint(
        self, *, endpoint_type: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeEndpointResponse:
        """Returns or creates a unique endpoint specific to the Amazon Web Services account making the call. The first
        time DescribeEndpoint is called, an endpoint is created. All subsequent calls to DescribeEndpoint return the
        same endpoint. Requires permission to access the DescribeEndpoint action.

        Args:
            endpoint_type: The endpoint type. Valid endpoint types include: iot:Data - Returns a VeriSign signed data
                endpoint. iot:Data-ATS - Returns an ATS signed data endpoint. iot:CredentialProvider - Returns an IoT
                credentials provider API endpoint. iot:Jobs - Returns an IoT device management Jobs API endpoint. We
                strongly recommend that customers use the newer iot:Data-ATS endpoint type to avoid issues related to
                the widespread distrust of Symantec certificate authorities. ATS Signed Certificates are more secure and
                are trusted by most popular browsers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_endpoint(endpoint_type=endpoint_type, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> EndpointWithRawResponse:
        return self._with_raw_response


class AsyncEndpoint:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEndpointWithRawResponse(client, server, auth)

    async def describe_endpoint(
        self, *, endpoint_type: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeEndpointResponse:
        """Returns or creates a unique endpoint specific to the Amazon Web Services account making the call. The first
        time DescribeEndpoint is called, an endpoint is created. All subsequent calls to DescribeEndpoint return the
        same endpoint. Requires permission to access the DescribeEndpoint action.

        Args:
            endpoint_type: The endpoint type. Valid endpoint types include: iot:Data - Returns a VeriSign signed data
                endpoint. iot:Data-ATS - Returns an ATS signed data endpoint. iot:CredentialProvider - Returns an IoT
                credentials provider API endpoint. iot:Jobs - Returns an IoT device management Jobs API endpoint. We
                strongly recommend that customers use the newer iot:Data-ATS endpoint type to avoid issues related to
                the widespread distrust of Symantec certificate authorities. ATS Signed Certificates are more secure and
                are trusted by most popular browsers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_endpoint(
                endpoint_type=endpoint_type, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEndpointWithRawResponse:
        return self._with_raw_response


class EndpointWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_endpoint(
        self, *, endpoint_type: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEndpointResponse, DescribeEndpointErrorBody]:
        """Returns or creates a unique endpoint specific to the Amazon Web Services account making the call. The first
        time DescribeEndpoint is called, an endpoint is created. All subsequent calls to DescribeEndpoint return the
        same endpoint. Requires permission to access the DescribeEndpoint action.

        Args:
            endpoint_type: The endpoint type. Valid endpoint types include: iot:Data - Returns a VeriSign signed data
                endpoint. iot:Data-ATS - Returns an ATS signed data endpoint. iot:CredentialProvider - Returns an IoT
                credentials provider API endpoint. iot:Jobs - Returns an IoT device management Jobs API endpoint. We
                strongly recommend that customers use the newer iot:Data-ATS endpoint type to avoid issues related to
                the widespread distrust of Symantec certificate authorities. ATS Signed Certificates are more secure and
                are trusted by most popular browsers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/endpoint"),
            query_params=[param[str | None]("endpointType", endpoint_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeEndpointResponse],
            error_mapper=describe_endpoint_error_mapper,
            request_options=request_options,
        )


class AsyncEndpointWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_endpoint(
        self, *, endpoint_type: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeEndpointResponse, DescribeEndpointErrorBody]:
        """Returns or creates a unique endpoint specific to the Amazon Web Services account making the call. The first
        time DescribeEndpoint is called, an endpoint is created. All subsequent calls to DescribeEndpoint return the
        same endpoint. Requires permission to access the DescribeEndpoint action.

        Args:
            endpoint_type: The endpoint type. Valid endpoint types include: iot:Data - Returns a VeriSign signed data
                endpoint. iot:Data-ATS - Returns an ATS signed data endpoint. iot:CredentialProvider - Returns an IoT
                credentials provider API endpoint. iot:Jobs - Returns an IoT device management Jobs API endpoint. We
                strongly recommend that customers use the newer iot:Data-ATS endpoint type to avoid issues related to
                the widespread distrust of Symantec certificate authorities. ATS Signed Certificates are more secure and
                are trusted by most popular browsers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/endpoint"),
            query_params=[param[str | None]("endpointType", endpoint_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeEndpointResponse],
            error_mapper=describe_endpoint_error_mapper,
            request_options=request_options,
        )
