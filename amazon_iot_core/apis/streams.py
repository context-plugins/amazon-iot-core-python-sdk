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
from ..errors.create_stream_error import CreateStreamErrorBody, create_stream_error_mapper
from ..errors.delete_stream_error import DeleteStreamErrorBody, delete_stream_error_mapper
from ..errors.describe_stream_error import DescribeStreamErrorBody, describe_stream_error_mapper
from ..errors.list_streams_error import ListStreamsErrorBody, list_streams_error_mapper
from ..errors.update_stream_error import UpdateStreamErrorBody, update_stream_error_mapper
from ..models.create_stream_response import CreateStreamResponse
from ..models.describe_stream_response import DescribeStreamResponse
from ..models.list_streams_response import ListStreamsResponse
from ..models.streams_request import StreamsRequest, StreamsRequestDict
from ..models.streams_request_update_stream import StreamsRequestUpdateStream, StreamsRequestUpdateStreamDict
from ..models.update_stream_response import UpdateStreamResponse
from ..server.server import Server


class Streams:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StreamsWithRawResponse(client, server, auth)

    def create_stream(
        self,
        stream_id: str,
        *,
        body: StreamsRequest | StreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStreamResponse:
        """Creates a stream for delivering one or more large files in chunks over MQTT. A stream transports data bytes
        in chunks or blocks packaged as MQTT messages from a source like S3. You can have one or more files associated
        with a stream. Requires permission to access the CreateStream action.

        Args:
            stream_id: The stream ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | ResourceAlreadyExistsException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_stream(stream_id, body=body, request_options=request_options))

    def delete_stream(self, stream_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a stream. Requires permission to access the DeleteStream action.

        Args:
            stream_id: The stream ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_stream(stream_id, request_options=request_options))

    def describe_stream(
        self, stream_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeStreamResponse:
        """Gets information about a stream. Requires permission to access the DescribeStream action.

        Args:
            stream_id: The stream ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.describe_stream(stream_id, request_options=request_options))

    def list_streams(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamsResponse:
        """Lists all of the streams in your Amazon Web Services account. Requires permission to access the ListStreams
        action.

        Args:
            max_results: The maximum number of results to return at a time.
            next_token: A token used to get the next set of results.
            is_ascending_order: Set to true to return the list of streams in ascending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_streams(
                max_results=max_results,
                next_token=next_token,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    def update_stream(
        self,
        stream_id: str,
        *,
        body: StreamsRequestUpdateStream | StreamsRequestUpdateStreamDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateStreamResponse:
        """Updates an existing stream. The stream version will be incremented by one. Requires permission to access the
        UpdateStream action.

        Args:
            stream_id: The stream ID.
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
        return unwrap(self._with_raw_response.update_stream(stream_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> StreamsWithRawResponse:
        return self._with_raw_response


class AsyncStreams:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStreamsWithRawResponse(client, server, auth)

    async def create_stream(
        self,
        stream_id: str,
        *,
        body: StreamsRequest | StreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStreamResponse:
        """Creates a stream for delivering one or more large files in chunks over MQTT. A stream transports data bytes
        in chunks or blocks packaged as MQTT messages from a source like S3. You can have one or more files associated
        with a stream. Requires permission to access the CreateStream action.

        Args:
            stream_id: The stream ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceAlreadyExistsException ResourceNotFoundException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                ResourceNotFoundException | ResourceAlreadyExistsException | LimitExceededException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_stream(stream_id, body=body, request_options=request_options)
        )

    async def delete_stream(
        self, stream_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a stream. Requires permission to access the DeleteStream action.

        Args:
            stream_id: The stream ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeleteConflictException InternalFailureException InvalidRequestException; ThrottlingException
                ResourceNotFoundException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException | DeleteConflictException
                | InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_stream(stream_id, request_options=request_options))

    async def describe_stream(
        self, stream_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeStreamResponse:
        """Gets information about a stream. Requires permission to access the DescribeStream action.

        Args:
            stream_id: The stream ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ResourceNotFoundException | InternalFailureException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.describe_stream(stream_id, request_options=request_options))

    async def list_streams(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamsResponse:
        """Lists all of the streams in your Amazon Web Services account. Requires permission to access the ListStreams
        action.

        Args:
            max_results: The maximum number of results to return at a time.
            next_token: A token used to get the next set of results.
            is_ascending_order: Set to true to return the list of streams in ascending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ServiceUnavailableException
                UnauthorizedException ``error`` is ``InvalidRequestException | UnauthorizedException |
                InternalFailureException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_streams(
                max_results=max_results,
                next_token=next_token,
                is_ascending_order=is_ascending_order,
                request_options=request_options,
            ),
        )

    async def update_stream(
        self,
        stream_id: str,
        *,
        body: StreamsRequestUpdateStream | StreamsRequestUpdateStreamDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateStreamResponse:
        """Updates an existing stream. The stream version will be incremented by one. Requires permission to access the
        UpdateStream action.

        Args:
            stream_id: The stream ID.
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
            await self._with_raw_response.update_stream(stream_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncStreamsWithRawResponse:
        return self._with_raw_response


class StreamsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stream(
        self,
        stream_id: str,
        *,
        body: StreamsRequest | StreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamResponse, CreateStreamErrorBody]:
        """Creates a stream for delivering one or more large files in chunks over MQTT. A stream transports data bytes
        in chunks or blocks packaged as MQTT messages from a source like S3. You can have one or more files associated
        with a stream. Requires permission to access the CreateStream action.

        Args:
            stream_id: The stream ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/streams/{streamId}"),
            path_params=[param[str]("streamId", stream_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamsRequest | StreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStreamResponse],
            error_mapper=create_stream_error_mapper,
            request_options=request_options,
        )

    def delete_stream(
        self, stream_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteStreamErrorBody]:
        """Deletes a stream. Requires permission to access the DeleteStream action.

        Args:
            stream_id: The stream ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/streams/{streamId}"),
            path_params=[param[str]("streamId", stream_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_stream_error_mapper,
            request_options=request_options,
        )

    def describe_stream(
        self, stream_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeStreamResponse, DescribeStreamErrorBody]:
        """Gets information about a stream. Requires permission to access the DescribeStream action.

        Args:
            stream_id: The stream ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/streams/{streamId}"),
            path_params=[param[str]("streamId", stream_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeStreamResponse],
            error_mapper=describe_stream_error_mapper,
            request_options=request_options,
        )

    def list_streams(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamsResponse, ListStreamsErrorBody]:
        """Lists all of the streams in your Amazon Web Services account. Requires permission to access the ListStreams
        action.

        Args:
            max_results: The maximum number of results to return at a time.
            next_token: A token used to get the next set of results.
            is_ascending_order: Set to true to return the list of streams in ascending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/streams"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamsResponse],
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )

    def update_stream(
        self,
        stream_id: str,
        *,
        body: StreamsRequestUpdateStream | StreamsRequestUpdateStreamDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateStreamResponse, UpdateStreamErrorBody]:
        """Updates an existing stream. The stream version will be incremented by one. Requires permission to access the
        UpdateStream action.

        Args:
            stream_id: The stream ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/streams/{streamId}"),
            path_params=[param[str]("streamId", stream_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamsRequestUpdateStream | StreamsRequestUpdateStreamDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateStreamResponse],
            error_mapper=update_stream_error_mapper,
            request_options=request_options,
        )


class AsyncStreamsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stream(
        self,
        stream_id: str,
        *,
        body: StreamsRequest | StreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamResponse, CreateStreamErrorBody]:
        """Creates a stream for delivering one or more large files in chunks over MQTT. A stream transports data bytes
        in chunks or blocks packaged as MQTT messages from a source like S3. You can have one or more files associated
        with a stream. Requires permission to access the CreateStream action.

        Args:
            stream_id: The stream ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/streams/{streamId}"),
            path_params=[param[str]("streamId", stream_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamsRequest | StreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStreamResponse],
            error_mapper=create_stream_error_mapper,
            request_options=request_options,
        )

    async def delete_stream(
        self, stream_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteStreamErrorBody]:
        """Deletes a stream. Requires permission to access the DeleteStream action.

        Args:
            stream_id: The stream ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/streams/{streamId}"),
            path_params=[param[str]("streamId", stream_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_stream_error_mapper,
            request_options=request_options,
        )

    async def describe_stream(
        self, stream_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeStreamResponse, DescribeStreamErrorBody]:
        """Gets information about a stream. Requires permission to access the DescribeStream action.

        Args:
            stream_id: The stream ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/streams/{streamId}"),
            path_params=[param[str]("streamId", stream_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeStreamResponse],
            error_mapper=describe_stream_error_mapper,
            request_options=request_options,
        )

    async def list_streams(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        is_ascending_order: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamsResponse, ListStreamsErrorBody]:
        """Lists all of the streams in your Amazon Web Services account. Requires permission to access the ListStreams
        action.

        Args:
            max_results: The maximum number of results to return at a time.
            next_token: A token used to get the next set of results.
            is_ascending_order: Set to true to return the list of streams in ascending order.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/streams"),
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[bool | None]("isAscendingOrder", is_ascending_order),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamsResponse],
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )

    async def update_stream(
        self,
        stream_id: str,
        *,
        body: StreamsRequestUpdateStream | StreamsRequestUpdateStreamDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateStreamResponse, UpdateStreamErrorBody]:
        """Updates an existing stream. The stream version will be incremented by one. Requires permission to access the
        UpdateStream action.

        Args:
            stream_id: The stream ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/streams/{streamId}"),
            path_params=[param[str]("streamId", stream_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamsRequestUpdateStream | StreamsRequestUpdateStreamDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateStreamResponse],
            error_mapper=update_stream_error_mapper,
            request_options=request_options,
        )
