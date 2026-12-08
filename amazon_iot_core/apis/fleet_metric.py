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
from ..errors.create_fleet_metric_error import CreateFleetMetricErrorBody, create_fleet_metric_error_mapper
from ..errors.delete_fleet_metric_error import DeleteFleetMetricErrorBody, delete_fleet_metric_error_mapper
from ..errors.describe_fleet_metric_error import DescribeFleetMetricErrorBody, describe_fleet_metric_error_mapper
from ..errors.list_fleet_metrics_error import ListFleetMetricsErrorBody, list_fleet_metrics_error_mapper
from ..errors.update_fleet_metric_error import UpdateFleetMetricErrorBody, update_fleet_metric_error_mapper
from ..models.create_fleet_metric_response import CreateFleetMetricResponse
from ..models.describe_fleet_metric_response import DescribeFleetMetricResponse
from ..models.fleet_metric_request import FleetMetricRequest, FleetMetricRequestDict
from ..models.fleet_metric_request_update_fleet_metric import (
    FleetMetricRequestUpdateFleetMetric,
    FleetMetricRequestUpdateFleetMetricDict,
)
from ..models.list_fleet_metrics_response import ListFleetMetricsResponse
from ..server.server import Server


class FleetMetric:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FleetMetricWithRawResponse(client, server, auth)

    def create_fleet_metric(
        self,
        metric_name: str,
        *,
        body: FleetMetricRequest | FleetMetricRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFleetMetricResponse:
        """Creates a fleet metric. Requires permission to access the CreateFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException LimitExceededException
                ResourceAlreadyExistsException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``IndexNotReadyException | UnauthorizedException |
                ResourceNotFoundException | ResourceAlreadyExistsException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_fleet_metric(metric_name, body=body, request_options=request_options)
        )

    def delete_fleet_metric(
        self,
        metric_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified fleet metric. Returns successfully with no error if the deletion is successful or you
        specify a fleet metric that doesn't exist. Requires permission to access the DeleteFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to delete.
            expected_version: The expected version of the fleet metric to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException VersionConflictException ``error`` is ``InvalidRequestException |
                UnauthorizedException | VersionConflictException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_fleet_metric(
                metric_name, expected_version=expected_version, request_options=request_options
            ),
        )

    def describe_fleet_metric(
        self, metric_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeFleetMetricResponse:
        """Gets information about the specified fleet metric. Requires permission to access the DescribeFleetMetric
        action.

        Args:
            metric_name: The name of the fleet metric to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_fleet_metric(metric_name, request_options=request_options))

    def list_fleet_metrics(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFleetMetricsResponse:
        """Lists all your fleet metrics. Requires permission to access the ListFleetMetrics action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_fleet_metrics(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_fleet_metric(
        self,
        metric_name: str,
        *,
        body: FleetMetricRequestUpdateFleetMetric | FleetMetricRequestUpdateFleetMetricDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the data for a fleet metric. Requires permission to access the UpdateFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException VersionConflictException ``error`` is
                ``IndexNotReadyException | UnauthorizedException | ResourceNotFoundException | VersionConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_fleet_metric(metric_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> FleetMetricWithRawResponse:
        return self._with_raw_response


class AsyncFleetMetric:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFleetMetricWithRawResponse(client, server, auth)

    async def create_fleet_metric(
        self,
        metric_name: str,
        *,
        body: FleetMetricRequest | FleetMetricRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFleetMetricResponse:
        """Creates a fleet metric. Requires permission to access the CreateFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException LimitExceededException
                ResourceAlreadyExistsException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``IndexNotReadyException | UnauthorizedException |
                ResourceNotFoundException | ResourceAlreadyExistsException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_fleet_metric(metric_name, body=body, request_options=request_options)
        )

    async def delete_fleet_metric(
        self,
        metric_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes the specified fleet metric. Returns successfully with no error if the deletion is successful or you
        specify a fleet metric that doesn't exist. Requires permission to access the DeleteFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to delete.
            expected_version: The expected version of the fleet metric to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException VersionConflictException ``error`` is ``InvalidRequestException |
                UnauthorizedException | VersionConflictException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_fleet_metric(
                metric_name, expected_version=expected_version, request_options=request_options
            ),
        )

    async def describe_fleet_metric(
        self, metric_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeFleetMetricResponse:
        """Gets information about the specified fleet metric. Requires permission to access the DescribeFleetMetric
        action.

        Args:
            metric_name: The name of the fleet metric to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.describe_fleet_metric(metric_name, request_options=request_options))

    async def list_fleet_metrics(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFleetMetricsResponse:
        """Lists all your fleet metrics. Requires permission to access the ListFleetMetrics action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return in this operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_fleet_metrics(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_fleet_metric(
        self,
        metric_name: str,
        *,
        body: FleetMetricRequestUpdateFleetMetric | FleetMetricRequestUpdateFleetMetricDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates the data for a fleet metric. Requires permission to access the UpdateFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException VersionConflictException ``error`` is
                ``IndexNotReadyException | UnauthorizedException | ResourceNotFoundException | VersionConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_fleet_metric(metric_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncFleetMetricWithRawResponse:
        return self._with_raw_response


class FleetMetricWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_fleet_metric(
        self,
        metric_name: str,
        *,
        body: FleetMetricRequest | FleetMetricRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFleetMetricResponse, CreateFleetMetricErrorBody]:
        """Creates a fleet metric. Requires permission to access the CreateFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/fleet-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FleetMetricRequest | FleetMetricRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFleetMetricResponse],
            error_mapper=create_fleet_metric_error_mapper,
            request_options=request_options,
        )

    def delete_fleet_metric(
        self,
        metric_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteFleetMetricErrorBody]:
        """Deletes the specified fleet metric. Returns successfully with no error if the deletion is successful or you
        specify a fleet metric that doesn't exist. Requires permission to access the DeleteFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to delete.
            expected_version: The expected version of the fleet metric to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/fleet-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_fleet_metric_error_mapper,
            request_options=request_options,
        )

    def describe_fleet_metric(
        self, metric_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeFleetMetricResponse, DescribeFleetMetricErrorBody]:
        """Gets information about the specified fleet metric. Requires permission to access the DescribeFleetMetric
        action.

        Args:
            metric_name: The name of the fleet metric to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fleet-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeFleetMetricResponse],
            error_mapper=describe_fleet_metric_error_mapper,
            request_options=request_options,
        )

    def list_fleet_metrics(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFleetMetricsResponse, ListFleetMetricsErrorBody]:
        """Lists all your fleet metrics. Requires permission to access the ListFleetMetrics action.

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
            url_template=self._server.default("/fleet-metrics"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFleetMetricsResponse],
            error_mapper=list_fleet_metrics_error_mapper,
            request_options=request_options,
        )

    def update_fleet_metric(
        self,
        metric_name: str,
        *,
        body: FleetMetricRequestUpdateFleetMetric | FleetMetricRequestUpdateFleetMetricDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateFleetMetricErrorBody]:
        """Updates the data for a fleet metric. Requires permission to access the UpdateFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/fleet-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FleetMetricRequestUpdateFleetMetric | FleetMetricRequestUpdateFleetMetricDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_fleet_metric_error_mapper,
            request_options=request_options,
        )


class AsyncFleetMetricWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_fleet_metric(
        self,
        metric_name: str,
        *,
        body: FleetMetricRequest | FleetMetricRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFleetMetricResponse, CreateFleetMetricErrorBody]:
        """Creates a fleet metric. Requires permission to access the CreateFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/fleet-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FleetMetricRequest | FleetMetricRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFleetMetricResponse],
            error_mapper=create_fleet_metric_error_mapper,
            request_options=request_options,
        )

    async def delete_fleet_metric(
        self,
        metric_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteFleetMetricErrorBody]:
        """Deletes the specified fleet metric. Returns successfully with no error if the deletion is successful or you
        specify a fleet metric that doesn't exist. Requires permission to access the DeleteFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to delete.
            expected_version: The expected version of the fleet metric to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/fleet-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_fleet_metric_error_mapper,
            request_options=request_options,
        )

    async def describe_fleet_metric(
        self, metric_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeFleetMetricResponse, DescribeFleetMetricErrorBody]:
        """Gets information about the specified fleet metric. Requires permission to access the DescribeFleetMetric
        action.

        Args:
            metric_name: The name of the fleet metric to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/fleet-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeFleetMetricResponse],
            error_mapper=describe_fleet_metric_error_mapper,
            request_options=request_options,
        )

    async def list_fleet_metrics(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFleetMetricsResponse, ListFleetMetricsErrorBody]:
        """Lists all your fleet metrics. Requires permission to access the ListFleetMetrics action.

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
            url_template=self._server.default("/fleet-metrics"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFleetMetricsResponse],
            error_mapper=list_fleet_metrics_error_mapper,
            request_options=request_options,
        )

    async def update_fleet_metric(
        self,
        metric_name: str,
        *,
        body: FleetMetricRequestUpdateFleetMetric | FleetMetricRequestUpdateFleetMetricDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdateFleetMetricErrorBody]:
        """Updates the data for a fleet metric. Requires permission to access the UpdateFleetMetric action.

        Args:
            metric_name: The name of the fleet metric to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/fleet-metric/{metricName}"),
            path_params=[param[str]("metricName", metric_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FleetMetricRequestUpdateFleetMetric | FleetMetricRequestUpdateFleetMetricDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_fleet_metric_error_mapper,
            request_options=request_options,
        )
