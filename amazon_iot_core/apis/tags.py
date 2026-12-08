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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_tags_for_resource_aws_io_t_tags_api_error import (
    ListTagsForResourceAwsIoTTagsApiErrorBody,
    list_tags_for_resource_aws_io_t_tags_api_error_mapper,
)
from ..errors.list_tags_for_resource_aws_io_t_tags_api_post_error import (
    ListTagsForResourceAwsIoTTagsApiPostErrorBody,
    list_tags_for_resource_aws_io_t_tags_api_post_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource_aws_io_t_tags_api_error import (
    TagResourceAwsIoTTagsApiErrorBody,
    tag_resource_aws_io_t_tags_api_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource1_error import UntagResource1ErrorBody, untag_resource1_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.api_iotdeviceadvisor_list_tags_for_resource_response import ApiIotdeviceadvisorListTagsForResourceResponse
from ..models.enums.x_amz_target_aws_io_t_tags_api import XAmzTargetAwsIoTTagsApiOrStr
from ..models.list_tags_for_resource_response import ListTagsForResourceResponse
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..models.tags_request_tag_resource import TagsRequestTagResource, TagsRequestTagResourceDict
from ..server.server import Server


class Tags:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagsWithRawResponse(client, server, auth)

    def list_tags_for_resource(
        self, resource_arn: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ListTagsForResourceResponse:
        """Lists the tags (metadata) you have assigned to the resource. Requires permission to access the
        ListTagsForResource action.

        Args:
            resource_arn: The ARN of the resource.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource(
                resource_arn, next_token=next_token, request_options=request_options
            ),
        )

    def list_tags_for_resource_aws_io_t_tags_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiIotdeviceadvisorListTagsForResourceResponse:
        """Lists the tags attached to an IoT Device Advisor resource. Requires permission to access the
        ListTagsForResource action.

        Args:
            resource_arn: The resource ARN of the IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_aws_io_t_tags_api(
                resource_arn, request_options=request_options
            ),
        )

    def list_tags_for_resource_aws_io_t_tags_api_post(
        self, x_amz_target: XAmzTargetAwsIoTTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the tags for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_tags_for_resource_aws_io_t_tags_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    def tag_resource(
        self, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.
        Requires permission to access the TagResource action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceNotFoundException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(body=body, request_options=request_options))

    def tag_resource_aws_io_t_tags_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds to and modifies existing tags of an IoT Device Advisor resource. Requires permission to access the
        TagResource action.

        Args:
            resource_arn: The resource ARN of an IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.tag_resource_aws_io_t_tags_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes one or more tags from a resource.

        Args:
            resource_arn: The ARN of the resource to remove tags from.
            tag_keys: A list of the keys of the tags to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options))

    def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes tags from an IoT Device Advisor resource. Requires permission to access the UntagResource action.

        Args:
            resource_arn: The resource ARN of an IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            tag_keys: List of tag keys to remove from the IoT Device Advisor resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource1(resource_arn, tag_keys, request_options=request_options))

    @property
    def with_raw_response(self) -> TagsWithRawResponse:
        return self._with_raw_response


class AsyncTags:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagsWithRawResponse(client, server, auth)

    async def list_tags_for_resource(
        self,
        resource_arn: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTagsForResourceResponse:
        """Lists the tags (metadata) you have assigned to the resource. Requires permission to access the
        ListTagsForResource action.

        Args:
            resource_arn: The ARN of the resource.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(
                resource_arn, next_token=next_token, request_options=request_options
            ),
        )

    async def list_tags_for_resource_aws_io_t_tags_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiIotdeviceadvisorListTagsForResourceResponse:
        """Lists the tags attached to an IoT Device Advisor resource. Requires permission to access the
        ListTagsForResource action.

        Args:
            resource_arn: The resource ARN of the IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_aws_io_t_tags_api(
                resource_arn, request_options=request_options
            ),
        )

    async def list_tags_for_resource_aws_io_t_tags_api_post(
        self, x_amz_target: XAmzTargetAwsIoTTagsApiOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the tags for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource_aws_io_t_tags_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    async def tag_resource(
        self,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.
        Requires permission to access the TagResource action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException LimitExceededException
                ResourceNotFoundException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(body=body, request_options=request_options))

    async def tag_resource_aws_io_t_tags_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds to and modifies existing tags of an IoT Device Advisor resource. Requires permission to access the
        TagResource action.

        Args:
            resource_arn: The resource ARN of an IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource_aws_io_t_tags_api(
                resource_arn, body=body, request_options=request_options
            ),
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes one or more tags from a resource.

        Args:
            resource_arn: The ARN of the resource to remove tags from.
            tag_keys: A list of the keys of the tags to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ApiIotwirelessValidationException |
                ApiIotwirelessResourceNotFoundException | ApiIotwirelessConflictException |
                ApiIotwirelessThrottlingException | ApiIotwirelessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options)
        )

    async def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes tags from an IoT Device Advisor resource. Requires permission to access the UntagResource action.

        Args:
            resource_arn: The resource ARN of an IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            tag_keys: List of tag keys to remove from the IoT Device Advisor resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``ApiIotdeviceadvisorValidationException | ApiIotdeviceadvisorResourceNotFoundException |
                ApiIotdeviceadvisorInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource1(resource_arn, tag_keys, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTagsWithRawResponse:
        return self._with_raw_response


class TagsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_tags_for_resource(
        self, resource_arn: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists the tags (metadata) you have assigned to the resource. Requires permission to access the
        ListTagsForResource action.

        Args:
            resource_arn: The ARN of the resource.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags"),
            query_params=[param[str]("resourceArn", resource_arn), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_aws_io_t_tags_api(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiIotdeviceadvisorListTagsForResourceResponse, ListTagsForResourceAwsIoTTagsApiErrorBody]:
        """Lists the tags attached to an IoT Device Advisor resource. Requires permission to access the
        ListTagsForResource action.

        Args:
            resource_arn: The resource ARN of the IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ApiIotdeviceadvisorListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_aws_io_t_tags_api_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource_aws_io_t_tags_api_post(
        self, x_amz_target: XAmzTargetAwsIoTTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceAwsIoTTagsApiPostErrorBody]:
        """Lists the tags for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetAwsIoTTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_aws_io_t_tags_api_post_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.
        Requires permission to access the TagResource action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource_aws_io_t_tags_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAwsIoTTagsApiErrorBody]:
        """Adds to and modifies existing tags of an IoT Device Advisor resource. Requires permission to access the
        TagResource action.

        Args:
            resource_arn: The resource ARN of an IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quinary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequestTagResource | TagsRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_aws_io_t_tags_api_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes one or more tags from a resource.

        Args:
            resource_arn: The ARN of the resource to remove tags from.
            tag_keys: A list of the keys of the tags to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/tags"),
            query_params=[param[str]("resourceArn", resource_arn), param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResource1ErrorBody]:
        """Removes tags from an IoT Device Advisor resource. Requires permission to access the UntagResource action.

        Args:
            resource_arn: The resource ARN of an IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            tag_keys: List of tag keys to remove from the IoT Device Advisor resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.quinary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource1_error_mapper,
            request_options=request_options,
        )


class AsyncTagsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_tags_for_resource(
        self,
        resource_arn: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]:
        """Lists the tags (metadata) you have assigned to the resource. Requires permission to access the
        ListTagsForResource action.

        Args:
            resource_arn: The ARN of the resource.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags"),
            query_params=[param[str]("resourceArn", resource_arn), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_aws_io_t_tags_api(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiIotdeviceadvisorListTagsForResourceResponse, ListTagsForResourceAwsIoTTagsApiErrorBody]:
        """Lists the tags attached to an IoT Device Advisor resource. Requires permission to access the
        ListTagsForResource action.

        Args:
            resource_arn: The resource ARN of the IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.quinary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ApiIotdeviceadvisorListTagsForResourceResponse],
            error_mapper=list_tags_for_resource_aws_io_t_tags_api_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource_aws_io_t_tags_api_post(
        self, x_amz_target: XAmzTargetAwsIoTTagsApiOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceAwsIoTTagsApiPostErrorBody]:
        """Lists the tags for the specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetAwsIoTTagsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_aws_io_t_tags_api_post_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Adds to or modifies the tags of the given resource. Tags are metadata which can be used to manage a resource.
        Requires permission to access the TagResource action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource_aws_io_t_tags_api(
        self,
        resource_arn: str,
        *,
        body: TagsRequestTagResource | TagsRequestTagResourceDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceAwsIoTTagsApiErrorBody]:
        """Adds to and modifies existing tags of an IoT Device Advisor resource. Requires permission to access the
        TagResource action.

        Args:
            resource_arn: The resource ARN of an IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quinary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequestTagResource | TagsRequestTagResourceDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_aws_io_t_tags_api_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes one or more tags from a resource.

        Args:
            resource_arn: The ARN of the resource to remove tags from.
            tag_keys: A list of the keys of the tags to remove from the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/tags"),
            query_params=[param[str]("resourceArn", resource_arn), param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource1(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResource1ErrorBody]:
        """Removes tags from an IoT Device Advisor resource. Requires permission to access the UntagResource action.

        Args:
            resource_arn: The resource ARN of an IoT Device Advisor resource. This can be SuiteDefinition ARN or
                SuiteRun ARN.
            tag_keys: List of tag keys to remove from the IoT Device Advisor resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.quinary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource1_error_mapper,
            request_options=request_options,
        )
