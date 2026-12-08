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
from ..errors.describe_index_error import DescribeIndexErrorBody, describe_index_error_mapper
from ..errors.get_buckets_aggregation_error import GetBucketsAggregationErrorBody, get_buckets_aggregation_error_mapper
from ..errors.get_cardinality_error import GetCardinalityErrorBody, get_cardinality_error_mapper
from ..errors.get_percentiles_error import GetPercentilesErrorBody, get_percentiles_error_mapper
from ..errors.get_statistics_error import GetStatisticsErrorBody, get_statistics_error_mapper
from ..errors.list_indices_error import ListIndicesErrorBody, list_indices_error_mapper
from ..errors.search_index_error import SearchIndexErrorBody, search_index_error_mapper
from ..models.describe_index_response import DescribeIndexResponse
from ..models.get_buckets_aggregation_response import GetBucketsAggregationResponse
from ..models.get_cardinality_response import GetCardinalityResponse
from ..models.get_percentiles_response import GetPercentilesResponse
from ..models.get_statistics_response import GetStatisticsResponse
from ..models.indices_buckets_request import IndicesBucketsRequest, IndicesBucketsRequestDict
from ..models.indices_cardinality_request import IndicesCardinalityRequest, IndicesCardinalityRequestDict
from ..models.indices_percentiles_request import IndicesPercentilesRequest, IndicesPercentilesRequestDict
from ..models.indices_search_request import IndicesSearchRequest, IndicesSearchRequestDict
from ..models.indices_statistics_request import IndicesStatisticsRequest, IndicesStatisticsRequestDict
from ..models.list_indices_response import ListIndicesResponse
from ..models.search_index_response import SearchIndexResponse
from ..server.server import Server


class Indices:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IndicesWithRawResponse(client, server, auth)

    def describe_index(
        self, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeIndexResponse:
        """Describes a search index. Requires permission to access the DescribeIndex action.

        Args:
            index_name: The index name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_index(index_name, request_options=request_options))

    def get_buckets_aggregation(
        self,
        *,
        body: IndicesBucketsRequest | IndicesBucketsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetBucketsAggregationResponse:
        """Aggregates on indexed data with search queries pertaining to particular fields. Requires permission to access
        the GetBucketsAggregation action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``IndexNotReadyException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_buckets_aggregation(body=body, request_options=request_options))

    def get_cardinality(
        self,
        *,
        body: IndicesCardinalityRequest | IndicesCardinalityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCardinalityResponse:
        """Returns the approximate count of unique values that match the query. Requires permission to access the
        GetCardinality action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``IndexNotReadyException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_cardinality(body=body, request_options=request_options))

    def get_percentiles(
        self,
        *,
        body: IndicesPercentilesRequest | IndicesPercentilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetPercentilesResponse:
        """Groups the aggregated values that match the query into percentile groupings. The default percentile groupings
        are: 1,5,25,50,75,95,99, although you can specify your own when you call GetPercentiles. This function returns a
        value for each percentile group specified (or the default percentile groupings). The percentile group "1"
        contains the aggregated field value that occurs in approximately one percent of the values that match the query.
        The percentile group "5" contains the aggregated field value that occurs in approximately five percent of the
        values that match the query, and so on. The result is an approximation, the more values that match the query,
        the more accurate the percentile values. Requires permission to access the GetPercentiles action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``IndexNotReadyException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_percentiles(body=body, request_options=request_options))

    def get_statistics(
        self,
        *,
        body: IndicesStatisticsRequest | IndicesStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetStatisticsResponse:
        """Returns the count, average, sum, minimum, maximum, sum of squares, variance, and standard deviation for the
        specified aggregated field. If the aggregation field is of type String, only the count statistic is returned.
        Requires permission to access the GetStatistics action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``IndexNotReadyException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_statistics(body=body, request_options=request_options))

    def list_indices(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIndicesResponse:
        """Lists the search indices. Requires permission to access the ListIndices action.

        Args:
            next_token: The token used to get the next set of results, or null if there are no additional results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_indices(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def search_index(
        self,
        *,
        body: IndicesSearchRequest | IndicesSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchIndexResponse:
        """Searches the specified index. If a device has never connected to IoT Core or was disconnected for more than 1
        hour before fleet indexing's thingConnectivityIndexingMode was enabled, the connectivity object for this device
        in the response will have the connected field set to false with no additional session details. Requires
        permission to access the SearchIndex action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidQueryException; InvalidRequestException; ThrottlingException
                InternalFailureException ResourceNotFoundException ServiceUnavailableException UnauthorizedException
                ``error`` is ``IndexNotReadyException | UnauthorizedException | ResourceNotFoundException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.search_index(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> IndicesWithRawResponse:
        return self._with_raw_response


class AsyncIndices:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIndicesWithRawResponse(client, server, auth)

    async def describe_index(
        self, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeIndexResponse:
        """Describes a search index. Requires permission to access the DescribeIndex action.

        Args:
            index_name: The index name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.describe_index(index_name, request_options=request_options))

    async def get_buckets_aggregation(
        self,
        *,
        body: IndicesBucketsRequest | IndicesBucketsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetBucketsAggregationResponse:
        """Aggregates on indexed data with search queries pertaining to particular fields. Requires permission to access
        the GetBucketsAggregation action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``IndexNotReadyException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_buckets_aggregation(body=body, request_options=request_options))

    async def get_cardinality(
        self,
        *,
        body: IndicesCardinalityRequest | IndicesCardinalityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCardinalityResponse:
        """Returns the approximate count of unique values that match the query. Requires permission to access the
        GetCardinality action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``IndexNotReadyException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_cardinality(body=body, request_options=request_options))

    async def get_percentiles(
        self,
        *,
        body: IndicesPercentilesRequest | IndicesPercentilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetPercentilesResponse:
        """Groups the aggregated values that match the query into percentile groupings. The default percentile groupings
        are: 1,5,25,50,75,95,99, although you can specify your own when you call GetPercentiles. This function returns a
        value for each percentile group specified (or the default percentile groupings). The percentile group "1"
        contains the aggregated field value that occurs in approximately one percent of the values that match the query.
        The percentile group "5" contains the aggregated field value that occurs in approximately five percent of the
        values that match the query, and so on. The result is an approximation, the more values that match the query,
        the more accurate the percentile values. Requires permission to access the GetPercentiles action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``IndexNotReadyException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_percentiles(body=body, request_options=request_options))

    async def get_statistics(
        self,
        *,
        body: IndicesStatisticsRequest | IndicesStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStatisticsResponse:
        """Returns the count, average, sum, minimum, maximum, sum of squares, variance, and standard deviation for the
        specified aggregated field. If the aggregation field is of type String, only the count statistic is returned.
        Requires permission to access the GetStatistics action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidAggregationException; InvalidQueryException;
                InvalidRequestException; ThrottlingException InternalFailureException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``IndexNotReadyException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_statistics(body=body, request_options=request_options))

    async def list_indices(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIndicesResponse:
        """Lists the search indices. Requires permission to access the ListIndices action.

        Args:
            next_token: The token used to get the next set of results, or null if there are no additional results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_indices(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def search_index(
        self,
        *,
        body: IndicesSearchRequest | IndicesSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchIndexResponse:
        """Searches the specified index. If a device has never connected to IoT Core or was disconnected for more than 1
        hour before fleet indexing's thingConnectivityIndexingMode was enabled, the connectivity object for this device
        in the response will have the connected field set to false with no additional session details. Requires
        permission to access the SearchIndex action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IndexNotReadyException; InvalidQueryException; InvalidRequestException; ThrottlingException
                InternalFailureException ResourceNotFoundException ServiceUnavailableException UnauthorizedException
                ``error`` is ``IndexNotReadyException | UnauthorizedException | ResourceNotFoundException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.search_index(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIndicesWithRawResponse:
        return self._with_raw_response


class IndicesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_index(
        self, index_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeIndexResponse, DescribeIndexErrorBody]:
        """Describes a search index. Requires permission to access the DescribeIndex action.

        Args:
            index_name: The index name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/indices/{indexName}"),
            path_params=[param[str]("indexName", index_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeIndexResponse],
            error_mapper=describe_index_error_mapper,
            request_options=request_options,
        )

    def get_buckets_aggregation(
        self,
        *,
        body: IndicesBucketsRequest | IndicesBucketsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBucketsAggregationResponse, GetBucketsAggregationErrorBody]:
        """Aggregates on indexed data with search queries pertaining to particular fields. Requires permission to access
        the GetBucketsAggregation action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/buckets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesBucketsRequest | IndicesBucketsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBucketsAggregationResponse],
            error_mapper=get_buckets_aggregation_error_mapper,
            request_options=request_options,
        )

    def get_cardinality(
        self,
        *,
        body: IndicesCardinalityRequest | IndicesCardinalityRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCardinalityResponse, GetCardinalityErrorBody]:
        """Returns the approximate count of unique values that match the query. Requires permission to access the
        GetCardinality action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/cardinality"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesCardinalityRequest | IndicesCardinalityRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCardinalityResponse],
            error_mapper=get_cardinality_error_mapper,
            request_options=request_options,
        )

    def get_percentiles(
        self,
        *,
        body: IndicesPercentilesRequest | IndicesPercentilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPercentilesResponse, GetPercentilesErrorBody]:
        """Groups the aggregated values that match the query into percentile groupings. The default percentile groupings
        are: 1,5,25,50,75,95,99, although you can specify your own when you call GetPercentiles. This function returns a
        value for each percentile group specified (or the default percentile groupings). The percentile group "1"
        contains the aggregated field value that occurs in approximately one percent of the values that match the query.
        The percentile group "5" contains the aggregated field value that occurs in approximately five percent of the
        values that match the query, and so on. The result is an approximation, the more values that match the query,
        the more accurate the percentile values. Requires permission to access the GetPercentiles action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/percentiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesPercentilesRequest | IndicesPercentilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPercentilesResponse],
            error_mapper=get_percentiles_error_mapper,
            request_options=request_options,
        )

    def get_statistics(
        self,
        *,
        body: IndicesStatisticsRequest | IndicesStatisticsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStatisticsResponse, GetStatisticsErrorBody]:
        """Returns the count, average, sum, minimum, maximum, sum of squares, variance, and standard deviation for the
        specified aggregated field. If the aggregation field is of type String, only the count statistic is returned.
        Requires permission to access the GetStatistics action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesStatisticsRequest | IndicesStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStatisticsResponse],
            error_mapper=get_statistics_error_mapper,
            request_options=request_options,
        )

    def list_indices(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIndicesResponse, ListIndicesErrorBody]:
        """Lists the search indices. Requires permission to access the ListIndices action.

        Args:
            next_token: The token used to get the next set of results, or null if there are no additional results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/indices"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIndicesResponse],
            error_mapper=list_indices_error_mapper,
            request_options=request_options,
        )

    def search_index(
        self,
        *,
        body: IndicesSearchRequest | IndicesSearchRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchIndexResponse, SearchIndexErrorBody]:
        """Searches the specified index. If a device has never connected to IoT Core or was disconnected for more than 1
        hour before fleet indexing's thingConnectivityIndexingMode was enabled, the connectivity object for this device
        in the response will have the connected field set to false with no additional session details. Requires
        permission to access the SearchIndex action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/search"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesSearchRequest | IndicesSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchIndexResponse],
            error_mapper=search_index_error_mapper,
            request_options=request_options,
        )


class AsyncIndicesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_index(
        self, index_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeIndexResponse, DescribeIndexErrorBody]:
        """Describes a search index. Requires permission to access the DescribeIndex action.

        Args:
            index_name: The index name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/indices/{indexName}"),
            path_params=[param[str]("indexName", index_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeIndexResponse],
            error_mapper=describe_index_error_mapper,
            request_options=request_options,
        )

    async def get_buckets_aggregation(
        self,
        *,
        body: IndicesBucketsRequest | IndicesBucketsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetBucketsAggregationResponse, GetBucketsAggregationErrorBody]:
        """Aggregates on indexed data with search queries pertaining to particular fields. Requires permission to access
        the GetBucketsAggregation action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/buckets"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesBucketsRequest | IndicesBucketsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBucketsAggregationResponse],
            error_mapper=get_buckets_aggregation_error_mapper,
            request_options=request_options,
        )

    async def get_cardinality(
        self,
        *,
        body: IndicesCardinalityRequest | IndicesCardinalityRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCardinalityResponse, GetCardinalityErrorBody]:
        """Returns the approximate count of unique values that match the query. Requires permission to access the
        GetCardinality action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/cardinality"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesCardinalityRequest | IndicesCardinalityRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCardinalityResponse],
            error_mapper=get_cardinality_error_mapper,
            request_options=request_options,
        )

    async def get_percentiles(
        self,
        *,
        body: IndicesPercentilesRequest | IndicesPercentilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetPercentilesResponse, GetPercentilesErrorBody]:
        """Groups the aggregated values that match the query into percentile groupings. The default percentile groupings
        are: 1,5,25,50,75,95,99, although you can specify your own when you call GetPercentiles. This function returns a
        value for each percentile group specified (or the default percentile groupings). The percentile group "1"
        contains the aggregated field value that occurs in approximately one percent of the values that match the query.
        The percentile group "5" contains the aggregated field value that occurs in approximately five percent of the
        values that match the query, and so on. The result is an approximation, the more values that match the query,
        the more accurate the percentile values. Requires permission to access the GetPercentiles action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/percentiles"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesPercentilesRequest | IndicesPercentilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPercentilesResponse],
            error_mapper=get_percentiles_error_mapper,
            request_options=request_options,
        )

    async def get_statistics(
        self,
        *,
        body: IndicesStatisticsRequest | IndicesStatisticsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStatisticsResponse, GetStatisticsErrorBody]:
        """Returns the count, average, sum, minimum, maximum, sum of squares, variance, and standard deviation for the
        specified aggregated field. If the aggregation field is of type String, only the count statistic is returned.
        Requires permission to access the GetStatistics action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesStatisticsRequest | IndicesStatisticsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStatisticsResponse],
            error_mapper=get_statistics_error_mapper,
            request_options=request_options,
        )

    async def list_indices(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIndicesResponse, ListIndicesErrorBody]:
        """Lists the search indices. Requires permission to access the ListIndices action.

        Args:
            next_token: The token used to get the next set of results, or null if there are no additional results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/indices"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIndicesResponse],
            error_mapper=list_indices_error_mapper,
            request_options=request_options,
        )

    async def search_index(
        self,
        *,
        body: IndicesSearchRequest | IndicesSearchRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchIndexResponse, SearchIndexErrorBody]:
        """Searches the specified index. If a device has never connected to IoT Core or was disconnected for more than 1
        hour before fleet indexing's thingConnectivityIndexingMode was enabled, the connectivity object for this device
        in the response will have the connected field set to false with no additional session details. Requires
        permission to access the SearchIndex action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/indices/search"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IndicesSearchRequest | IndicesSearchRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchIndexResponse],
            error_mapper=search_index_error_mapper,
            request_options=request_options,
        )
