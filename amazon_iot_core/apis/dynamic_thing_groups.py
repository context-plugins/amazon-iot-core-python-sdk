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
from ..errors.create_dynamic_thing_group_error import (
    CreateDynamicThingGroupErrorBody,
    create_dynamic_thing_group_error_mapper,
)
from ..errors.delete_dynamic_thing_group_error import (
    DeleteDynamicThingGroupErrorBody,
    delete_dynamic_thing_group_error_mapper,
)
from ..errors.update_dynamic_thing_group_error import (
    UpdateDynamicThingGroupErrorBody,
    update_dynamic_thing_group_error_mapper,
)
from ..models.create_dynamic_thing_group_response import CreateDynamicThingGroupResponse
from ..models.dynamic_thing_groups_request import DynamicThingGroupsRequest, DynamicThingGroupsRequestDict
from ..models.dynamic_thing_groups_request_update_dynamic_thing_group import (
    DynamicThingGroupsRequestUpdateDynamicThingGroup,
    DynamicThingGroupsRequestUpdateDynamicThingGroupDict,
)
from ..models.update_dynamic_thing_group_response import UpdateDynamicThingGroupResponse
from ..server.server import Server


class DynamicThingGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DynamicThingGroupsWithRawResponse(client, server, auth)

    def create_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        body: DynamicThingGroupsRequest | DynamicThingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDynamicThingGroupResponse:
        """Creates a dynamic thing group. Requires permission to access the CreateDynamicThingGroup action.

        Args:
            thing_group_name: The dynamic thing group name to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidQueryException; InvalidRequestException; ThrottlingException
                LimitExceededException ResourceAlreadyExistsException ResourceNotFoundException ``error`` is
                ``InvalidQueryException | ResourceNotFoundException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.create_dynamic_thing_group(
                thing_group_name, body=body, request_options=request_options
            ),
        )

    def delete_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a dynamic thing group. Requires permission to access the DeleteDynamicThingGroup action.

        Args:
            thing_group_name: The name of the dynamic thing group to delete.
            expected_version: The expected version of the dynamic thing group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException VersionConflictException
                ``error`` is ``InvalidRequestException | VersionConflictException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_dynamic_thing_group(
                thing_group_name, expected_version=expected_version, request_options=request_options
            ),
        )

    def update_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        body: (
            DynamicThingGroupsRequestUpdateDynamicThingGroup
            | DynamicThingGroupsRequestUpdateDynamicThingGroupDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDynamicThingGroupResponse:
        """Updates a dynamic thing group. Requires permission to access the UpdateDynamicThingGroup action.

        Args:
            thing_group_name: The name of the dynamic thing group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidQueryException; InvalidRequestException; ThrottlingException
                ResourceNotFoundException VersionConflictException ``error`` is ``InvalidQueryException |
                ResourceNotFoundException | VersionConflictException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.update_dynamic_thing_group(
                thing_group_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DynamicThingGroupsWithRawResponse:
        return self._with_raw_response


class AsyncDynamicThingGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDynamicThingGroupsWithRawResponse(client, server, auth)

    async def create_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        body: DynamicThingGroupsRequest | DynamicThingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDynamicThingGroupResponse:
        """Creates a dynamic thing group. Requires permission to access the CreateDynamicThingGroup action.

        Args:
            thing_group_name: The dynamic thing group name to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidQueryException; InvalidRequestException; ThrottlingException
                LimitExceededException ResourceAlreadyExistsException ResourceNotFoundException ``error`` is
                ``InvalidQueryException | ResourceNotFoundException | ResourceAlreadyExistsException |
                LimitExceededException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_dynamic_thing_group(
                thing_group_name, body=body, request_options=request_options
            ),
        )

    async def delete_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a dynamic thing group. Requires permission to access the DeleteDynamicThingGroup action.

        Args:
            thing_group_name: The name of the dynamic thing group to delete.
            expected_version: The expected version of the dynamic thing group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException VersionConflictException
                ``error`` is ``InvalidRequestException | VersionConflictException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_dynamic_thing_group(
                thing_group_name, expected_version=expected_version, request_options=request_options
            ),
        )

    async def update_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        body: (
            DynamicThingGroupsRequestUpdateDynamicThingGroup
            | DynamicThingGroupsRequestUpdateDynamicThingGroupDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDynamicThingGroupResponse:
        """Updates a dynamic thing group. Requires permission to access the UpdateDynamicThingGroup action.

        Args:
            thing_group_name: The name of the dynamic thing group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidQueryException; InvalidRequestException; ThrottlingException
                ResourceNotFoundException VersionConflictException ``error`` is ``InvalidQueryException |
                ResourceNotFoundException | VersionConflictException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_dynamic_thing_group(
                thing_group_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDynamicThingGroupsWithRawResponse:
        return self._with_raw_response


class DynamicThingGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        body: DynamicThingGroupsRequest | DynamicThingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDynamicThingGroupResponse, CreateDynamicThingGroupErrorBody]:
        """Creates a dynamic thing group. Requires permission to access the CreateDynamicThingGroup action.

        Args:
            thing_group_name: The dynamic thing group name to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dynamic-thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DynamicThingGroupsRequest | DynamicThingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDynamicThingGroupResponse],
            error_mapper=create_dynamic_thing_group_error_mapper,
            request_options=request_options,
        )

    def delete_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteDynamicThingGroupErrorBody]:
        """Deletes a dynamic thing group. Requires permission to access the DeleteDynamicThingGroup action.

        Args:
            thing_group_name: The name of the dynamic thing group to delete.
            expected_version: The expected version of the dynamic thing group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dynamic-thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_dynamic_thing_group_error_mapper,
            request_options=request_options,
        )

    def update_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        body: (
            DynamicThingGroupsRequestUpdateDynamicThingGroup
            | DynamicThingGroupsRequestUpdateDynamicThingGroupDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDynamicThingGroupResponse, UpdateDynamicThingGroupErrorBody]:
        """Updates a dynamic thing group. Requires permission to access the UpdateDynamicThingGroup action.

        Args:
            thing_group_name: The name of the dynamic thing group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/dynamic-thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DynamicThingGroupsRequestUpdateDynamicThingGroup
                    | DynamicThingGroupsRequestUpdateDynamicThingGroupDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDynamicThingGroupResponse],
            error_mapper=update_dynamic_thing_group_error_mapper,
            request_options=request_options,
        )


class AsyncDynamicThingGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        body: DynamicThingGroupsRequest | DynamicThingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDynamicThingGroupResponse, CreateDynamicThingGroupErrorBody]:
        """Creates a dynamic thing group. Requires permission to access the CreateDynamicThingGroup action.

        Args:
            thing_group_name: The dynamic thing group name to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/dynamic-thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DynamicThingGroupsRequest | DynamicThingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDynamicThingGroupResponse],
            error_mapper=create_dynamic_thing_group_error_mapper,
            request_options=request_options,
        )

    async def delete_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteDynamicThingGroupErrorBody]:
        """Deletes a dynamic thing group. Requires permission to access the DeleteDynamicThingGroup action.

        Args:
            thing_group_name: The name of the dynamic thing group to delete.
            expected_version: The expected version of the dynamic thing group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/dynamic-thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_dynamic_thing_group_error_mapper,
            request_options=request_options,
        )

    async def update_dynamic_thing_group(
        self,
        thing_group_name: str,
        *,
        body: (
            DynamicThingGroupsRequestUpdateDynamicThingGroup
            | DynamicThingGroupsRequestUpdateDynamicThingGroupDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDynamicThingGroupResponse, UpdateDynamicThingGroupErrorBody]:
        """Updates a dynamic thing group. Requires permission to access the UpdateDynamicThingGroup action.

        Args:
            thing_group_name: The name of the dynamic thing group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/dynamic-thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DynamicThingGroupsRequestUpdateDynamicThingGroup
                    | DynamicThingGroupsRequestUpdateDynamicThingGroupDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDynamicThingGroupResponse],
            error_mapper=update_dynamic_thing_group_error_mapper,
            request_options=request_options,
        )
