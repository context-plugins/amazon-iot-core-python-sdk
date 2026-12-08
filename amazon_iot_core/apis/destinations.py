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
from ..errors.create_topic_rule_destination_error import (
    CreateTopicRuleDestinationErrorBody,
    create_topic_rule_destination_error_mapper,
)
from ..errors.delete_destination_error import DeleteDestinationErrorBody, delete_destination_error_mapper
from ..errors.delete_topic_rule_destination_error import (
    DeleteTopicRuleDestinationErrorBody,
    delete_topic_rule_destination_error_mapper,
)
from ..errors.get_destination_error import GetDestinationErrorBody, get_destination_error_mapper
from ..errors.get_topic_rule_destination_error import (
    GetTopicRuleDestinationErrorBody,
    get_topic_rule_destination_error_mapper,
)
from ..errors.list_topic_rule_destinations_error import (
    ListTopicRuleDestinationsErrorBody,
    list_topic_rule_destinations_error_mapper,
)
from ..errors.update_destination_error import UpdateDestinationErrorBody, update_destination_error_mapper
from ..errors.update_topic_rule_destination_error import (
    UpdateTopicRuleDestinationErrorBody,
    update_topic_rule_destination_error_mapper,
)
from ..models.create_topic_rule_destination_response import CreateTopicRuleDestinationResponse
from ..models.destinations_request import DestinationsRequest, DestinationsRequestDict
from ..models.destinations_request_update_destination import (
    DestinationsRequestUpdateDestination,
    DestinationsRequestUpdateDestinationDict,
)
from ..models.destinations_request_update_topic_rule_destination import (
    DestinationsRequestUpdateTopicRuleDestination,
    DestinationsRequestUpdateTopicRuleDestinationDict,
)
from ..models.get_destination_response import GetDestinationResponse
from ..models.get_topic_rule_destination_response import GetTopicRuleDestinationResponse
from ..models.list_topic_rule_destinations_response import ListTopicRuleDestinationsResponse
from ..server.server import Server


class Destinations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DestinationsWithRawResponse(client, server, auth)

    def create_topic_rule_destination(
        self,
        *,
        body: DestinationsRequest | DestinationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTopicRuleDestinationResponse:
        """Creates a topic rule destination. The destination must be confirmed prior to use. Requires permission to
        access the CreateTopicRuleDestination action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException; ResourceAlreadyExistsException InternalException
                InvalidRequestException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ConflictingResourceUpdateException |
                InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_topic_rule_destination(body=body, request_options=request_options))

    def delete_destination(self, name: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a destination.

        Args:
            name: The name of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_destination(name, request_options=request_options))

    def delete_topic_rule_destination(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a topic rule destination. Requires permission to access the DeleteTopicRuleDestination action.

        Args:
            arn: The ARN of the topic rule destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_topic_rule_destination(arn, request_options=request_options))

    def get_destination(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDestinationResponse:
        """Gets information about a destination.

        Args:
            name: The name of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_destination(name, request_options=request_options))

    def get_topic_rule_destination(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTopicRuleDestinationResponse:
        """Gets information about a topic rule destination. Requires permission to access the GetTopicRuleDestination
        action.

        Args:
            arn: The ARN of the topic rule destination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_topic_rule_destination(arn, request_options=request_options))

    def list_topic_rule_destinations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTopicRuleDestinationsResponse:
        """Lists all the topic rule destinations in your Amazon Web Services account. Requires permission to access the
        ListTopicRuleDestinations action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_topic_rule_destinations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_destination(
        self,
        name: str,
        *,
        body: DestinationsRequestUpdateDestination | DestinationsRequestUpdateDestinationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a destination.

        Args:
            name: The new name of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_destination(name, body=body, request_options=request_options))

    def update_topic_rule_destination(
        self,
        *,
        body: (
            DestinationsRequestUpdateTopicRuleDestination | DestinationsRequestUpdateTopicRuleDestinationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a topic rule destination. You use this to change the status, endpoint URL, or confirmation URL of the
        destination. Requires permission to access the UpdateTopicRuleDestination action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.update_topic_rule_destination(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DestinationsWithRawResponse:
        return self._with_raw_response


class AsyncDestinations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDestinationsWithRawResponse(client, server, auth)

    async def create_topic_rule_destination(
        self,
        *,
        body: DestinationsRequest | DestinationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTopicRuleDestinationResponse:
        """Creates a topic rule destination. The destination must be confirmed prior to use. Requires permission to
        access the CreateTopicRuleDestination action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException; ResourceAlreadyExistsException InternalException
                InvalidRequestException ServiceUnavailableException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | ConflictingResourceUpdateException |
                InternalException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_topic_rule_destination(body=body, request_options=request_options)
        )

    async def delete_destination(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a destination.

        Args:
            name: The name of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ApiIotwirelessValidationException |
                AccessDeniedException | ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_destination(name, request_options=request_options))

    async def delete_topic_rule_destination(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a topic rule destination. Requires permission to access the DeleteTopicRuleDestination action.

        Args:
            arn: The ARN of the topic rule destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_topic_rule_destination(arn, request_options=request_options))

    async def get_destination(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDestinationResponse:
        """Gets information about a destination.

        Args:
            name: The name of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_destination(name, request_options=request_options))

    async def get_topic_rule_destination(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTopicRuleDestinationResponse:
        """Gets information about a topic rule destination. Requires permission to access the GetTopicRuleDestination
        action.

        Args:
            arn: The ARN of the topic rule destination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_topic_rule_destination(arn, request_options=request_options))

    async def list_topic_rule_destinations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTopicRuleDestinationsResponse:
        """Lists all the topic rule destinations in your Amazon Web Services account. Requires permission to access the
        ListTopicRuleDestinations action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalException InvalidRequestException ServiceUnavailableException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_topic_rule_destinations(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_destination(
        self,
        name: str,
        *,
        body: DestinationsRequestUpdateDestination | DestinationsRequestUpdateDestinationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates properties of a destination.

        Args:
            name: The new name of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException | AccessDeniedException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessThrottlingException |
                ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_destination(name, body=body, request_options=request_options)
        )

    async def update_topic_rule_destination(
        self,
        *,
        body: (
            DestinationsRequestUpdateTopicRuleDestination | DestinationsRequestUpdateTopicRuleDestinationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a topic rule destination. You use this to change the status, endpoint URL, or confirmation URL of the
        destination. Requires permission to access the UpdateTopicRuleDestination action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictingResourceUpdateException InternalException InvalidRequestException
                ServiceUnavailableException UnauthorizedException ``error`` is ``InvalidRequestException |
                UnauthorizedException | ConflictingResourceUpdateException | InternalException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_topic_rule_destination(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDestinationsWithRawResponse:
        return self._with_raw_response


class DestinationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_topic_rule_destination(
        self,
        *,
        body: DestinationsRequest | DestinationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTopicRuleDestinationResponse, CreateTopicRuleDestinationErrorBody]:
        """Creates a topic rule destination. The destination must be confirmed prior to use. Requires permission to
        access the CreateTopicRuleDestination action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/destinations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DestinationsRequest | DestinationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTopicRuleDestinationResponse],
            error_mapper=create_topic_rule_destination_error_mapper,
            request_options=request_options,
        )

    def delete_destination(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDestinationErrorBody]:
        """Deletes a destination.

        Args:
            name: The name of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/destinations/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_destination_error_mapper,
            request_options=request_options,
        )

    def delete_topic_rule_destination(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTopicRuleDestinationErrorBody]:
        """Deletes a topic rule destination. Requires permission to access the DeleteTopicRuleDestination action.

        Args:
            arn: The ARN of the topic rule destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/destinations/{arn+}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_topic_rule_destination_error_mapper,
            request_options=request_options,
        )

    def get_destination(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDestinationResponse, GetDestinationErrorBody]:
        """Gets information about a destination.

        Args:
            name: The name of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/destinations/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDestinationResponse],
            error_mapper=get_destination_error_mapper,
            request_options=request_options,
        )

    def get_topic_rule_destination(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTopicRuleDestinationResponse, GetTopicRuleDestinationErrorBody]:
        """Gets information about a topic rule destination. Requires permission to access the GetTopicRuleDestination
        action.

        Args:
            arn: The ARN of the topic rule destination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/destinations/{arn+}"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTopicRuleDestinationResponse],
            error_mapper=get_topic_rule_destination_error_mapper,
            request_options=request_options,
        )

    def list_topic_rule_destinations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTopicRuleDestinationsResponse, ListTopicRuleDestinationsErrorBody]:
        """Lists all the topic rule destinations in your Amazon Web Services account. Requires permission to access the
        ListTopicRuleDestinations action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/destinations"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTopicRuleDestinationsResponse],
            error_mapper=list_topic_rule_destinations_error_mapper,
            request_options=request_options,
        )

    def update_destination(
        self,
        name: str,
        *,
        body: DestinationsRequestUpdateDestination | DestinationsRequestUpdateDestinationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDestinationErrorBody]:
        """Updates properties of a destination.

        Args:
            name: The new name of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/destinations/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DestinationsRequestUpdateDestination | DestinationsRequestUpdateDestinationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_destination_error_mapper,
            request_options=request_options,
        )

    def update_topic_rule_destination(
        self,
        *,
        body: (
            DestinationsRequestUpdateTopicRuleDestination | DestinationsRequestUpdateTopicRuleDestinationDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTopicRuleDestinationErrorBody]:
        """Updates a topic rule destination. You use this to change the status, endpoint URL, or confirmation URL of the
        destination. Requires permission to access the UpdateTopicRuleDestination action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/destinations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DestinationsRequestUpdateTopicRuleDestination | DestinationsRequestUpdateTopicRuleDestinationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_topic_rule_destination_error_mapper,
            request_options=request_options,
        )


class AsyncDestinationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_topic_rule_destination(
        self,
        *,
        body: DestinationsRequest | DestinationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTopicRuleDestinationResponse, CreateTopicRuleDestinationErrorBody]:
        """Creates a topic rule destination. The destination must be confirmed prior to use. Requires permission to
        access the CreateTopicRuleDestination action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/destinations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DestinationsRequest | DestinationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTopicRuleDestinationResponse],
            error_mapper=create_topic_rule_destination_error_mapper,
            request_options=request_options,
        )

    async def delete_destination(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDestinationErrorBody]:
        """Deletes a destination.

        Args:
            name: The name of the resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/destinations/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_destination_error_mapper,
            request_options=request_options,
        )

    async def delete_topic_rule_destination(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTopicRuleDestinationErrorBody]:
        """Deletes a topic rule destination. Requires permission to access the DeleteTopicRuleDestination action.

        Args:
            arn: The ARN of the topic rule destination to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/destinations/{arn+}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_topic_rule_destination_error_mapper,
            request_options=request_options,
        )

    async def get_destination(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDestinationResponse, GetDestinationErrorBody]:
        """Gets information about a destination.

        Args:
            name: The name of the resource to get.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/destinations/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDestinationResponse],
            error_mapper=get_destination_error_mapper,
            request_options=request_options,
        )

    async def get_topic_rule_destination(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTopicRuleDestinationResponse, GetTopicRuleDestinationErrorBody]:
        """Gets information about a topic rule destination. Requires permission to access the GetTopicRuleDestination
        action.

        Args:
            arn: The ARN of the topic rule destination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/destinations/{arn+}"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTopicRuleDestinationResponse],
            error_mapper=get_topic_rule_destination_error_mapper,
            request_options=request_options,
        )

    async def list_topic_rule_destinations(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTopicRuleDestinationsResponse, ListTopicRuleDestinationsErrorBody]:
        """Lists all the topic rule destinations in your Amazon Web Services account. Requires permission to access the
        ListTopicRuleDestinations action.

        Args:
            max_results: The maximum number of results to return at one time.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/destinations"),
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTopicRuleDestinationsResponse],
            error_mapper=list_topic_rule_destinations_error_mapper,
            request_options=request_options,
        )

    async def update_destination(
        self,
        name: str,
        *,
        body: DestinationsRequestUpdateDestination | DestinationsRequestUpdateDestinationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDestinationErrorBody]:
        """Updates properties of a destination.

        Args:
            name: The new name of the resource.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.secondary("/destinations/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DestinationsRequestUpdateDestination | DestinationsRequestUpdateDestinationDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_destination_error_mapper,
            request_options=request_options,
        )

    async def update_topic_rule_destination(
        self,
        *,
        body: (
            DestinationsRequestUpdateTopicRuleDestination | DestinationsRequestUpdateTopicRuleDestinationDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTopicRuleDestinationErrorBody]:
        """Updates a topic rule destination. You use this to change the status, endpoint URL, or confirmation URL of the
        destination. Requires permission to access the UpdateTopicRuleDestination action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/destinations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DestinationsRequestUpdateTopicRuleDestination | DestinationsRequestUpdateTopicRuleDestinationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_topic_rule_destination_error_mapper,
            request_options=request_options,
        )
