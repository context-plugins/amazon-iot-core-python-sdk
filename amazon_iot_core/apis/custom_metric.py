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
from ..errors.create_custom_metric_error import CreateCustomMetricErrorBody, create_custom_metric_error_mapper
from ..errors.delete_custom_metric_error import DeleteCustomMetricErrorBody, delete_custom_metric_error_mapper
from ..errors.describe_custom_metric_error import DescribeCustomMetricErrorBody, describe_custom_metric_error_mapper
from ..errors.list_custom_metrics_error import ListCustomMetricsErrorBody, list_custom_metrics_error_mapper
from ..errors.update_custom_metric_error import UpdateCustomMetricErrorBody, update_custom_metric_error_mapper
from ..models.create_custom_metric_response import CreateCustomMetricResponse
from ..models.custom_metric_request import CustomMetricRequest, CustomMetricRequestDict
from ..models.custom_metric_request_update_custom_metric import (
    CustomMetricRequestUpdateCustomMetric,
    CustomMetricRequestUpdateCustomMetricDict,
)
from ..models.describe_custom_metric_response import DescribeCustomMetricResponse
from ..models.list_custom_metrics_response import ListCustomMetricsResponse
from ..models.update_custom_metric_response import UpdateCustomMetricResponse
from ..server.server import Server


class CustomMetric:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomMetricWithRawResponse(client, server, auth)

    def create_custom_metric(
        self,
        metric_name: str,
        *,
        body: CustomMetricRequest | CustomMetricRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCustomMetricResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Use this API to define a
        Custom Metric published by your devices to Device Defender. Requires permission to access the CreateCustomMetric
        action.

        Args:
            metric_name: The name of the custom metric. This will be used in the metric report submitted from the
                device/thing. The name can't begin with aws:. You can't change the name after you define it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.create_custom_metric(metric_name, body=body, request_options=request_options)
        )

    def delete_custom_metric(
        self, metric_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Deletes a Device
        Defender detect custom metric. Requires permission to access the DeleteCustomMetric action. Before you can
        delete a custom metric, you must first remove the custom metric from all security profiles it's a part of. The
        security profile associated with the custom metric can be found using the ListSecurityProfiles API with
        metricName set to your custom metric name.

        Args:
            metric_name: The name of the custom metric.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.delete_custom_metric(metric_name, request_options=request_options))

    def describe_custom_metric(
        self, metric_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeCustomMetricResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender detect custom metric. Requires permission to access the DescribeCustomMetric action.

        Args:
            metric_name: The name of the custom metric.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_custom_metric(metric_name, request_options=request_options))

    def list_custom_metrics(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCustomMetricsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists your Device
        Defender detect custom metrics. Requires permission to access the ListCustomMetrics action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.list_custom_metrics(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_custom_metric(
        self,
        metric_name: str,
        *,
        body: CustomMetricRequestUpdateCustomMetric | CustomMetricRequestUpdateCustomMetricDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCustomMetricResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates a Device
        Defender detect custom metric. Requires permission to access the UpdateCustomMetric action.

        Args:
            metric_name: The name of the custom metric. Cannot be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_custom_metric(metric_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CustomMetricWithRawResponse:
        return self._with_raw_response


class AsyncCustomMetric:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomMetricWithRawResponse(client, server, auth)

    async def create_custom_metric(
        self,
        metric_name: str,
        *,
        body: CustomMetricRequest | CustomMetricRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCustomMetricResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Use this API to define a
        Custom Metric published by your devices to Device Defender. Requires permission to access the CreateCustomMetric
        action.

        Args:
            metric_name: The name of the custom metric. This will be used in the metric report submitted from the
                device/thing. The name can't begin with aws:. You can't change the name after you define it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_custom_metric(metric_name, body=body, request_options=request_options)
        )

    async def delete_custom_metric(
        self, metric_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Deletes a Device
        Defender detect custom metric. Requires permission to access the DeleteCustomMetric action. Before you can
        delete a custom metric, you must first remove the custom metric from all security profiles it's a part of. The
        security profile associated with the custom metric can be found using the ListSecurityProfiles API with
        metricName set to your custom metric name.

        Args:
            metric_name: The name of the custom metric.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.delete_custom_metric(metric_name, request_options=request_options))

    async def describe_custom_metric(
        self, metric_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeCustomMetricResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender detect custom metric. Requires permission to access the DescribeCustomMetric action.

        Args:
            metric_name: The name of the custom metric.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_custom_metric(metric_name, request_options=request_options)
        )

    async def list_custom_metrics(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCustomMetricsResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists your Device
        Defender detect custom metrics. Requires permission to access the ListCustomMetrics action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ``error`` is
                ``InvalidRequestException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_custom_metrics(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_custom_metric(
        self,
        metric_name: str,
        *,
        body: CustomMetricRequestUpdateCustomMetric | CustomMetricRequestUpdateCustomMetricDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCustomMetricResponse:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates a Device
        Defender detect custom metric. Requires permission to access the UpdateCustomMetric action.

        Args:
            metric_name: The name of the custom metric. Cannot be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_custom_metric(metric_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCustomMetricWithRawResponse:
        return self._with_raw_response


class CustomMetricWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_custom_metric(
        self,
        metric_name: str,
        *,
        body: CustomMetricRequest | CustomMetricRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomMetricResponse, CreateCustomMetricErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Use this API to define a
        Custom Metric published by your devices to Device Defender. Requires permission to access the CreateCustomMetric
        action.

        Args:
            metric_name: The name of the custom metric. This will be used in the metric report submitted from the
                device/thing. The name can't begin with aws:. You can't change the name after you define it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomMetricRequest | CustomMetricRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCustomMetricResponse],
            error_mapper=create_custom_metric_error_mapper,
            request_options=request_options,
        )

    def delete_custom_metric(
        self, metric_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomMetricErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Deletes a Device
        Defender detect custom metric. Requires permission to access the DeleteCustomMetric action. Before you can
        delete a custom metric, you must first remove the custom metric from all security profiles it's a part of. The
        security profile associated with the custom metric can be found using the ListSecurityProfiles API with
        metricName set to your custom metric name.

        Args:
            metric_name: The name of the custom metric.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/custom-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_custom_metric_error_mapper,
            request_options=request_options,
        )

    def describe_custom_metric(
        self, metric_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCustomMetricResponse, DescribeCustomMetricErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender detect custom metric. Requires permission to access the DescribeCustomMetric action.

        Args:
            metric_name: The name of the custom metric.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeCustomMetricResponse],
            error_mapper=describe_custom_metric_error_mapper,
            request_options=request_options,
        )

    def list_custom_metrics(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomMetricsResponse, ListCustomMetricsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists your Device
        Defender detect custom metrics. Requires permission to access the ListCustomMetrics action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-metrics"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCustomMetricsResponse],
            error_mapper=list_custom_metrics_error_mapper,
            request_options=request_options,
        )

    def update_custom_metric(
        self,
        metric_name: str,
        *,
        body: CustomMetricRequestUpdateCustomMetric | CustomMetricRequestUpdateCustomMetricDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCustomMetricResponse, UpdateCustomMetricErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates a Device
        Defender detect custom metric. Requires permission to access the UpdateCustomMetric action.

        Args:
            metric_name: The name of the custom metric. Cannot be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/custom-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomMetricRequestUpdateCustomMetric | CustomMetricRequestUpdateCustomMetricDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCustomMetricResponse],
            error_mapper=update_custom_metric_error_mapper,
            request_options=request_options,
        )


class AsyncCustomMetricWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_custom_metric(
        self,
        metric_name: str,
        *,
        body: CustomMetricRequest | CustomMetricRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCustomMetricResponse, CreateCustomMetricErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Use this API to define a
        Custom Metric published by your devices to Device Defender. Requires permission to access the CreateCustomMetric
        action.

        Args:
            metric_name: The name of the custom metric. This will be used in the metric report submitted from the
                device/thing. The name can't begin with aws:. You can't change the name after you define it.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/custom-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomMetricRequest | CustomMetricRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCustomMetricResponse],
            error_mapper=create_custom_metric_error_mapper,
            request_options=request_options,
        )

    async def delete_custom_metric(
        self, metric_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCustomMetricErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Deletes a Device
        Defender detect custom metric. Requires permission to access the DeleteCustomMetric action. Before you can
        delete a custom metric, you must first remove the custom metric from all security profiles it's a part of. The
        security profile associated with the custom metric can be found using the ListSecurityProfiles API with
        metricName set to your custom metric name.

        Args:
            metric_name: The name of the custom metric.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/custom-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_custom_metric_error_mapper,
            request_options=request_options,
        )

    async def describe_custom_metric(
        self, metric_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeCustomMetricResponse, DescribeCustomMetricErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Gets information about a
        Device Defender detect custom metric. Requires permission to access the DescribeCustomMetric action.

        Args:
            metric_name: The name of the custom metric.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeCustomMetricResponse],
            error_mapper=describe_custom_metric_error_mapper,
            request_options=request_options,
        )

    async def list_custom_metrics(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCustomMetricsResponse, ListCustomMetricsErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Lists your Device
        Defender detect custom metrics. Requires permission to access the ListCustomMetrics action.

        Args:
            next_token: The token for the next set of results.
            max_results: The maximum number of results to return at one time. The default is 25.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/custom-metrics"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCustomMetricsResponse],
            error_mapper=list_custom_metrics_error_mapper,
            request_options=request_options,
        )

    async def update_custom_metric(
        self,
        metric_name: str,
        *,
        body: CustomMetricRequestUpdateCustomMetric | CustomMetricRequestUpdateCustomMetricDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCustomMetricResponse, UpdateCustomMetricErrorBody]:
        """The IoT Device Defender detect feature will no longer be available to new customers starting August 31, 2026.
        If you would like to use the detect feature, sign up prior to August 31, 2026. To learn about alternatives to
        IoT Device Defender detect, see IoT Device Defender detect feature availability change in the IoT Device
        Defender Developer Guide. There is no change to IoT Device Defender audit availability. Updates a Device
        Defender detect custom metric. Requires permission to access the UpdateCustomMetric action.

        Args:
            metric_name: The name of the custom metric. Cannot be updated.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/custom-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CustomMetricRequestUpdateCustomMetric | CustomMetricRequestUpdateCustomMetricDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCustomMetricResponse],
            error_mapper=update_custom_metric_error_mapper,
            request_options=request_options,
        )
