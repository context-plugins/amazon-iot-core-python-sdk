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
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_attached_policies_error import ListAttachedPoliciesErrorBody, list_attached_policies_error_mapper
from ..models.list_attached_policies_response import ListAttachedPoliciesResponse
from ..server.server import Server


class AttachedPolicies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AttachedPoliciesWithRawResponse(client, server, auth)

    def list_attached_policies(
        self,
        target: str,
        *,
        recursive: bool | None = None,
        marker: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAttachedPoliciesResponse:
        """Lists the policies attached to the specified thing group. Requires permission to access the
        ListAttachedPolicies action.

        Args:
            target: The group or principal for which the policies will be listed. Valid principals are CertificateArn
                (arn:aws:iot:region:accountId:cert/certificateId), thingGroupArn
                (arn:aws:iot:region:accountId:thinggroup/groupName) and CognitoId (region:id).
            recursive: When true, recursively list attached policies.
            marker: The token to retrieve the next set of results.
            page_size: The maximum number of results to be returned per request.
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
            self._with_raw_response.list_attached_policies(
                target, recursive=recursive, marker=marker, page_size=page_size, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AttachedPoliciesWithRawResponse:
        return self._with_raw_response


class AsyncAttachedPolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAttachedPoliciesWithRawResponse(client, server, auth)

    async def list_attached_policies(
        self,
        target: str,
        *,
        recursive: bool | None = None,
        marker: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAttachedPoliciesResponse:
        """Lists the policies attached to the specified thing group. Requires permission to access the
        ListAttachedPolicies action.

        Args:
            target: The group or principal for which the policies will be listed. Valid principals are CertificateArn
                (arn:aws:iot:region:accountId:cert/certificateId), thingGroupArn
                (arn:aws:iot:region:accountId:thinggroup/groupName) and CognitoId (region:id).
            recursive: When true, recursively list attached policies.
            marker: The token to retrieve the next set of results.
            page_size: The maximum number of results to be returned per request.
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
            await self._with_raw_response.list_attached_policies(
                target, recursive=recursive, marker=marker, page_size=page_size, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAttachedPoliciesWithRawResponse:
        return self._with_raw_response


class AttachedPoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_attached_policies(
        self,
        target: str,
        *,
        recursive: bool | None = None,
        marker: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachedPoliciesResponse, ListAttachedPoliciesErrorBody]:
        """Lists the policies attached to the specified thing group. Requires permission to access the
        ListAttachedPolicies action.

        Args:
            target: The group or principal for which the policies will be listed. Valid principals are CertificateArn
                (arn:aws:iot:region:accountId:cert/certificateId), thingGroupArn
                (arn:aws:iot:region:accountId:thinggroup/groupName) and CognitoId (region:id).
            recursive: When true, recursively list attached policies.
            marker: The token to retrieve the next set of results.
            page_size: The maximum number of results to be returned per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attached-policies/{target}"),
            path_params=[param[str]("target", target)],
            query_params=[
                param[bool | None]("recursive", recursive),
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAttachedPoliciesResponse],
            error_mapper=list_attached_policies_error_mapper,
            request_options=request_options,
        )


class AsyncAttachedPoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_attached_policies(
        self,
        target: str,
        *,
        recursive: bool | None = None,
        marker: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAttachedPoliciesResponse, ListAttachedPoliciesErrorBody]:
        """Lists the policies attached to the specified thing group. Requires permission to access the
        ListAttachedPolicies action.

        Args:
            target: The group or principal for which the policies will be listed. Valid principals are CertificateArn
                (arn:aws:iot:region:accountId:cert/certificateId), thingGroupArn
                (arn:aws:iot:region:accountId:thinggroup/groupName) and CognitoId (region:id).
            recursive: When true, recursively list attached policies.
            marker: The token to retrieve the next set of results.
            page_size: The maximum number of results to be returned per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attached-policies/{target}"),
            path_params=[param[str]("target", target)],
            query_params=[
                param[bool | None]("recursive", recursive),
                param[str | None]("marker", marker),
                param[int | None]("pageSize", page_size),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAttachedPoliciesResponse],
            error_mapper=list_attached_policies_error_mapper,
            request_options=request_options,
        )
