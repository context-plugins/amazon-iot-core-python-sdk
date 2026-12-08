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
from ..errors.create_dimension_error import CreateDimensionErrorBody, create_dimension_error_mapper
from ..errors.delete_dimension_error import DeleteDimensionErrorBody, delete_dimension_error_mapper
from ..errors.describe_dimension_error import DescribeDimensionErrorBody, describe_dimension_error_mapper
from ..errors.list_dimensions_error import ListDimensionsErrorBody, list_dimensions_error_mapper
from ..errors.update_dimension_error import UpdateDimensionErrorBody, update_dimension_error_mapper
from ..models.create_dimension_response import CreateDimensionResponse
from ..models.describe_dimension_response import DescribeDimensionResponse
from ..models.dimensions_request import DimensionsRequest, DimensionsRequestDict
from ..models.dimensions_request_update_dimension import (
    DimensionsRequestUpdateDimension,
    DimensionsRequestUpdateDimensionDict,
)
from ..models.list_dimensions_response import ListDimensionsResponse
from ..models.update_dimension_response import UpdateDimensionResponse
from ..server.server import Server


class Dimensions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DimensionsWithRawResponse(client, server, auth)

    def create_dimension(
        self,
        name: str,
        *,
        body: DimensionsRequest | DimensionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDimensionResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Create a dimension that
        you can use to limit the scope of a metric used in a security profile for IoT Device Defender. For example,
        using a TOPIC_FILTER dimension, you can narrow down the scope of the metric only to MQTT topics whose name match
        the pattern specified in the dimension. Requires permission to access the CreateDimension action.

        Args:
            name: A unique identifier for the dimension. Choose something that describes the type and value to make it
                easy to remember what it does.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.create_dimension(name, body=body, request_options=request_options))

    def delete_dimension(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Removes the specified
        dimension from your Amazon Web Services accounts. Requires permission to access the DeleteDimension action.

        Args:
            name: The unique identifier for the dimension that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.delete_dimension(name, request_options=request_options))

    def describe_dimension(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeDimensionResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Provides details about a
        dimension that is defined in your Amazon Web Services accounts. Requires permission to access the
        DescribeDimension action.

        Args:
            name: The unique identifier for the dimension.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_dimension(name, request_options=request_options))

    def list_dimensions(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDimensionsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. List the set of
        dimensions that are defined for your Amazon Web Services accounts. Requires permission to access the
        ListDimensions action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to retrieve at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_dimensions(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_dimension(
        self,
        name: str,
        *,
        body: DimensionsRequestUpdateDimension | DimensionsRequestUpdateDimensionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDimensionResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates the definition
        for a dimension. You cannot change the type of a dimension after it is created (you can delete it and recreate
        it). Requires permission to access the UpdateDimension action.

        Args:
            name: A unique identifier for the dimension. Choose something that describes the type and value to make it
                easy to remember what it does.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.update_dimension(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DimensionsWithRawResponse:
        return self._with_raw_response


class AsyncDimensions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDimensionsWithRawResponse(client, server, auth)

    async def create_dimension(
        self,
        name: str,
        *,
        body: DimensionsRequest | DimensionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDimensionResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Create a dimension that
        you can use to limit the scope of a metric used in a security profile for IoT Device Defender. For example,
        using a TOPIC_FILTER dimension, you can narrow down the scope of the metric only to MQTT topics whose name match
        the pattern specified in the dimension. Requires permission to access the CreateDimension action.

        Args:
            name: A unique identifier for the dimension. Choose something that describes the type and value to make it
                easy to remember what it does.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.create_dimension(name, body=body, request_options=request_options))

    async def delete_dimension(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Removes the specified
        dimension from your Amazon Web Services accounts. Requires permission to access the DeleteDimension action.

        Args:
            name: The unique identifier for the dimension that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.delete_dimension(name, request_options=request_options))

    async def describe_dimension(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeDimensionResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Provides details about a
        dimension that is defined in your Amazon Web Services accounts. Requires permission to access the
        DescribeDimension action.

        Args:
            name: The unique identifier for the dimension.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(await self._with_raw_response.describe_dimension(name, request_options=request_options))

    async def list_dimensions(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDimensionsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. List the set of
        dimensions that are defined for your Amazon Web Services accounts. Requires permission to access the
        ListDimensions action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to retrieve at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_dimensions(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_dimension(
        self,
        name: str,
        *,
        body: DimensionsRequestUpdateDimension | DimensionsRequestUpdateDimensionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDimensionResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates the definition
        for a dimension. You cannot change the type of a dimension after it is created (you can delete it and recreate
        it). Requires permission to access the UpdateDimension action.

        Args:
            name: A unique identifier for the dimension. Choose something that describes the type and value to make it
                easy to remember what it does.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(await self._with_raw_response.update_dimension(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDimensionsWithRawResponse:
        return self._with_raw_response


class DimensionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dimension(
        self,
        name: str,
        *,
        body: DimensionsRequest | DimensionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDimensionResponse, CreateDimensionErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Create a dimension that
        you can use to limit the scope of a metric used in a security profile for IoT Device Defender. For example,
        using a TOPIC_FILTER dimension, you can narrow down the scope of the metric only to MQTT topics whose name match
        the pattern specified in the dimension. Requires permission to access the CreateDimension action.

        Args:
            name: A unique identifier for the dimension. Choose something that describes the type and value to make it
                easy to remember what it does.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dimensions/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DimensionsRequest | DimensionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDimensionResponse],
            error_mapper=create_dimension_error_mapper,
            request_options=request_options,
        )

    def delete_dimension(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDimensionErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Removes the specified
        dimension from your Amazon Web Services accounts. Requires permission to access the DeleteDimension action.

        Args:
            name: The unique identifier for the dimension that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dimensions/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_dimension_error_mapper,
            request_options=request_options,
        )

    def describe_dimension(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDimensionResponse, DescribeDimensionErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Provides details about a
        dimension that is defined in your Amazon Web Services accounts. Requires permission to access the
        DescribeDimension action.

        Args:
            name: The unique identifier for the dimension.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dimensions/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDimensionResponse],
            error_mapper=describe_dimension_error_mapper,
            request_options=request_options,
        )

    def list_dimensions(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDimensionsResponse, ListDimensionsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. List the set of
        dimensions that are defined for your Amazon Web Services accounts. Requires permission to access the
        ListDimensions action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to retrieve at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dimensions"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDimensionsResponse],
            error_mapper=list_dimensions_error_mapper,
            request_options=request_options,
        )

    def update_dimension(
        self,
        name: str,
        *,
        body: DimensionsRequestUpdateDimension | DimensionsRequestUpdateDimensionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDimensionResponse, UpdateDimensionErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates the definition
        for a dimension. You cannot change the type of a dimension after it is created (you can delete it and recreate
        it). Requires permission to access the UpdateDimension action.

        Args:
            name: A unique identifier for the dimension. Choose something that describes the type and value to make it
                easy to remember what it does.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/dimensions/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DimensionsRequestUpdateDimension | DimensionsRequestUpdateDimensionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDimensionResponse],
            error_mapper=update_dimension_error_mapper,
            request_options=request_options,
        )


class AsyncDimensionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dimension(
        self,
        name: str,
        *,
        body: DimensionsRequest | DimensionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDimensionResponse, CreateDimensionErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Create a dimension that
        you can use to limit the scope of a metric used in a security profile for IoT Device Defender. For example,
        using a TOPIC_FILTER dimension, you can narrow down the scope of the metric only to MQTT topics whose name match
        the pattern specified in the dimension. Requires permission to access the CreateDimension action.

        Args:
            name: A unique identifier for the dimension. Choose something that describes the type and value to make it
                easy to remember what it does.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dimensions/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DimensionsRequest | DimensionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDimensionResponse],
            error_mapper=create_dimension_error_mapper,
            request_options=request_options,
        )

    async def delete_dimension(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDimensionErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Removes the specified
        dimension from your Amazon Web Services accounts. Requires permission to access the DeleteDimension action.

        Args:
            name: The unique identifier for the dimension that you want to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dimensions/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_dimension_error_mapper,
            request_options=request_options,
        )

    async def describe_dimension(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeDimensionResponse, DescribeDimensionErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Provides details about a
        dimension that is defined in your Amazon Web Services accounts. Requires permission to access the
        DescribeDimension action.

        Args:
            name: The unique identifier for the dimension.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dimensions/{name}"),
            path_params=[param[str]("name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDimensionResponse],
            error_mapper=describe_dimension_error_mapper,
            request_options=request_options,
        )

    async def list_dimensions(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDimensionsResponse, ListDimensionsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. List the set of
        dimensions that are defined for your Amazon Web Services accounts. Requires permission to access the
        ListDimensions action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to retrieve at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/dimensions"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDimensionsResponse],
            error_mapper=list_dimensions_error_mapper,
            request_options=request_options,
        )

    async def update_dimension(
        self,
        name: str,
        *,
        body: DimensionsRequestUpdateDimension | DimensionsRequestUpdateDimensionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDimensionResponse, UpdateDimensionErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates the definition
        for a dimension. You cannot change the type of a dimension after it is created (you can delete it and recreate
        it). Requires permission to access the UpdateDimension action.

        Args:
            name: A unique identifier for the dimension. Choose something that describes the type and value to make it
                easy to remember what it does.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/dimensions/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DimensionsRequestUpdateDimension | DimensionsRequestUpdateDimensionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDimensionResponse],
            error_mapper=update_dimension_error_mapper,
            request_options=request_options,
        )
