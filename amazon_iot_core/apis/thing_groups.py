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
from ..errors.add_thing_to_thing_group_error import AddThingToThingGroupErrorBody, add_thing_to_thing_group_error_mapper
from ..errors.create_thing_group_error import CreateThingGroupErrorBody, create_thing_group_error_mapper
from ..errors.delete_thing_group_error import DeleteThingGroupErrorBody, delete_thing_group_error_mapper
from ..errors.describe_thing_group_error import DescribeThingGroupErrorBody, describe_thing_group_error_mapper
from ..errors.list_thing_groups_error import ListThingGroupsErrorBody, list_thing_groups_error_mapper
from ..errors.list_thing_groups_for_thing_error import (
    ListThingGroupsForThingErrorBody,
    list_thing_groups_for_thing_error_mapper,
)
from ..errors.list_things_in_thing_group_error import (
    ListThingsInThingGroupErrorBody,
    list_things_in_thing_group_error_mapper,
)
from ..errors.remove_thing_from_thing_group_error import (
    RemoveThingFromThingGroupErrorBody,
    remove_thing_from_thing_group_error_mapper,
)
from ..errors.update_thing_group_error import UpdateThingGroupErrorBody, update_thing_group_error_mapper
from ..errors.update_thing_groups_for_thing_error import (
    UpdateThingGroupsForThingErrorBody,
    update_thing_groups_for_thing_error_mapper,
)
from ..models.create_thing_group_response import CreateThingGroupResponse
from ..models.describe_thing_group_response import DescribeThingGroupResponse
from ..models.list_thing_groups_for_thing_response import ListThingGroupsForThingResponse
from ..models.list_thing_groups_response import ListThingGroupsResponse
from ..models.list_things_in_thing_group_response import ListThingsInThingGroupResponse
from ..models.thing_groups_add_thing_to_thing_group_request import (
    ThingGroupsAddThingToThingGroupRequest,
    ThingGroupsAddThingToThingGroupRequestDict,
)
from ..models.thing_groups_remove_thing_from_thing_group_request import (
    ThingGroupsRemoveThingFromThingGroupRequest,
    ThingGroupsRemoveThingFromThingGroupRequestDict,
)
from ..models.thing_groups_request import ThingGroupsRequest, ThingGroupsRequestDict
from ..models.thing_groups_request_update_thing_group import (
    ThingGroupsRequestUpdateThingGroup,
    ThingGroupsRequestUpdateThingGroupDict,
)
from ..models.thing_groups_update_thing_groups_for_thing_request import (
    ThingGroupsUpdateThingGroupsForThingRequest,
    ThingGroupsUpdateThingGroupsForThingRequestDict,
)
from ..models.update_thing_group_response import UpdateThingGroupResponse
from ..server.server import Server


class ThingGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ThingGroupsWithRawResponse(client, server, auth)

    def add_thing_to_thing_group(
        self,
        *,
        body: ThingGroupsAddThingToThingGroupRequest | ThingGroupsAddThingToThingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds a thing to a thing group. Requires permission to access the AddThingToThingGroup action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.add_thing_to_thing_group(body=body, request_options=request_options))

    def create_thing_group(
        self,
        thing_group_name: str,
        *,
        body: ThingGroupsRequest | ThingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateThingGroupResponse:
        """Create a thing group. This is a control plane operation. See Authorization for information about authorizing
        control plane actions. If the ThingGroup that you create has the exact same attributes as an existing
        ThingGroup, you will get a 200 success response. Requires permission to access the CreateThingGroup action.

        Args:
            thing_group_name: The thing group name to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.create_thing_group(thing_group_name, body=body, request_options=request_options)
        )

    def delete_thing_group(
        self,
        thing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a thing group. Requires permission to access the DeleteThingGroup action.

        Args:
            thing_group_name: The name of the thing group to delete.
            expected_version: The expected version of the thing group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException VersionConflictException
                ``error`` is ``InvalidRequestException | VersionConflictException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_thing_group(
                thing_group_name, expected_version=expected_version, request_options=request_options
            ),
        )

    def describe_thing_group(
        self, thing_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeThingGroupResponse:
        """Describe a thing group. Requires permission to access the DescribeThingGroup action.

        Args:
            thing_group_name: The name of the thing group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_thing_group(thing_group_name, request_options=request_options))

    def list_thing_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        parent_group: str | None = None,
        name_prefix_filter: str | None = None,
        recursive: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingGroupsResponse:
        """List the thing groups in your account. Requires permission to access the ListThingGroups action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            parent_group: A filter that limits the results to those with the specified parent group.
            name_prefix_filter: A filter that limits the results to those with the specified name prefix.
            recursive: If true, return child groups as well.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_thing_groups(
                next_token=next_token,
                max_results=max_results,
                parent_group=parent_group,
                name_prefix_filter=name_prefix_filter,
                recursive=recursive,
                request_options=request_options,
            ),
        )

    def list_thing_groups_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingGroupsForThingResponse:
        """List the thing groups to which the specified thing belongs. Requires permission to access the
        ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_thing_groups_for_thing(
                thing_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_things_in_thing_group(
        self,
        thing_group_name: str,
        *,
        recursive: bool | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingsInThingGroupResponse:
        """Lists the things in the specified group. Requires permission to access the ListThingsInThingGroup action.

        Args:
            thing_group_name: The thing group name.
            recursive: When true, list things in this thing group and in all child groups as well.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_things_in_thing_group(
                thing_group_name,
                recursive=recursive,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def remove_thing_from_thing_group(
        self,
        *,
        body: (
            ThingGroupsRemoveThingFromThingGroupRequest | ThingGroupsRemoveThingFromThingGroupRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove the specified thing from the specified group. You must specify either a thingGroupArn or a
        thingGroupName to identify the thing group and either a thingArn or a thingName to identify the thing to remove
        from the thing group. Requires permission to access the RemoveThingFromThingGroup action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.remove_thing_from_thing_group(body=body, request_options=request_options))

    def update_thing_group(
        self,
        thing_group_name: str,
        *,
        body: ThingGroupsRequestUpdateThingGroup | ThingGroupsRequestUpdateThingGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateThingGroupResponse:
        """Update a thing group. Requires permission to access the UpdateThingGroup action.

        Args:
            thing_group_name: The thing group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                VersionConflictException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                VersionConflictException | InternalFailureException | RawError``."""
        return unwrap(
            self._with_raw_response.update_thing_group(thing_group_name, body=body, request_options=request_options)
        )

    def update_thing_groups_for_thing(
        self,
        *,
        body: (
            ThingGroupsUpdateThingGroupsForThingRequest | ThingGroupsUpdateThingGroupsForThingRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the groups to which the thing belongs. Requires permission to access the UpdateThingGroupsForThing
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(self._with_raw_response.update_thing_groups_for_thing(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ThingGroupsWithRawResponse:
        return self._with_raw_response


class AsyncThingGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncThingGroupsWithRawResponse(client, server, auth)

    async def add_thing_to_thing_group(
        self,
        *,
        body: ThingGroupsAddThingToThingGroupRequest | ThingGroupsAddThingToThingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds a thing to a thing group. Requires permission to access the AddThingToThingGroup action.

        Args:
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
            await self._with_raw_response.add_thing_to_thing_group(body=body, request_options=request_options)
        )

    async def create_thing_group(
        self,
        thing_group_name: str,
        *,
        body: ThingGroupsRequest | ThingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateThingGroupResponse:
        """Create a thing group. This is a control plane operation. See Authorization for information about authorizing
        control plane actions. If the ThingGroup that you create has the exact same attributes as an existing
        ThingGroup, you will get a 200 success response. Requires permission to access the CreateThingGroup action.

        Args:
            thing_group_name: The thing group name to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException
                ResourceAlreadyExistsException ``error`` is ``InvalidRequestException | ResourceAlreadyExistsException |
                InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_thing_group(
                thing_group_name, body=body, request_options=request_options
            ),
        )

    async def delete_thing_group(
        self,
        thing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a thing group. Requires permission to access the DeleteThingGroup action.

        Args:
            thing_group_name: The name of the thing group to delete.
            expected_version: The expected version of the thing group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException VersionConflictException
                ``error`` is ``InvalidRequestException | VersionConflictException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_thing_group(
                thing_group_name, expected_version=expected_version, request_options=request_options
            ),
        )

    async def describe_thing_group(
        self, thing_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeThingGroupResponse:
        """Describe a thing group. Requires permission to access the DescribeThingGroup action.

        Args:
            thing_group_name: The name of the thing group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_thing_group(thing_group_name, request_options=request_options)
        )

    async def list_thing_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        parent_group: str | None = None,
        name_prefix_filter: str | None = None,
        recursive: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingGroupsResponse:
        """List the thing groups in your account. Requires permission to access the ListThingGroups action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            parent_group: A filter that limits the results to those with the specified parent group.
            name_prefix_filter: A filter that limits the results to those with the specified name prefix.
            recursive: If true, return child groups as well.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_thing_groups(
                next_token=next_token,
                max_results=max_results,
                parent_group=parent_group,
                name_prefix_filter=name_prefix_filter,
                recursive=recursive,
                request_options=request_options,
            ),
        )

    async def list_thing_groups_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingGroupsForThingResponse:
        """List the thing groups to which the specified thing belongs. Requires permission to access the
        ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_thing_groups_for_thing(
                thing_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_things_in_thing_group(
        self,
        thing_group_name: str,
        *,
        recursive: bool | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingsInThingGroupResponse:
        """Lists the things in the specified group. Requires permission to access the ListThingsInThingGroup action.

        Args:
            thing_group_name: The thing group name.
            recursive: When true, list things in this thing group and in all child groups as well.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_things_in_thing_group(
                thing_group_name,
                recursive=recursive,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def remove_thing_from_thing_group(
        self,
        *,
        body: (
            ThingGroupsRemoveThingFromThingGroupRequest | ThingGroupsRemoveThingFromThingGroupRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Remove the specified thing from the specified group. You must specify either a thingGroupArn or a
        thingGroupName to identify the thing group and either a thingArn or a thingName to identify the thing to remove
        from the thing group. Requires permission to access the RemoveThingFromThingGroup action.

        Args:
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
            await self._with_raw_response.remove_thing_from_thing_group(body=body, request_options=request_options)
        )

    async def update_thing_group(
        self,
        thing_group_name: str,
        *,
        body: ThingGroupsRequestUpdateThingGroup | ThingGroupsRequestUpdateThingGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateThingGroupResponse:
        """Update a thing group. Requires permission to access the UpdateThingGroup action.

        Args:
            thing_group_name: The thing group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                VersionConflictException ``error`` is ``InvalidRequestException | ResourceNotFoundException |
                VersionConflictException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_thing_group(
                thing_group_name, body=body, request_options=request_options
            ),
        )

    async def update_thing_groups_for_thing(
        self,
        *,
        body: (
            ThingGroupsUpdateThingGroupsForThingRequest | ThingGroupsUpdateThingGroupsForThingRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the groups to which the thing belongs. Requires permission to access the UpdateThingGroupsForThing
        action.

        Args:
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
            await self._with_raw_response.update_thing_groups_for_thing(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncThingGroupsWithRawResponse:
        return self._with_raw_response


class ThingGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_thing_to_thing_group(
        self,
        *,
        body: ThingGroupsAddThingToThingGroupRequest | ThingGroupsAddThingToThingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddThingToThingGroupErrorBody]:
        """Adds a thing to a thing group. Requires permission to access the AddThingToThingGroup action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/thing-groups/addThingToThingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingGroupsAddThingToThingGroupRequest | ThingGroupsAddThingToThingGroupRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=add_thing_to_thing_group_error_mapper,
            request_options=request_options,
        )

    def create_thing_group(
        self,
        thing_group_name: str,
        *,
        body: ThingGroupsRequest | ThingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThingGroupResponse, CreateThingGroupErrorBody]:
        """Create a thing group. This is a control plane operation. See Authorization for information about authorizing
        control plane actions. If the ThingGroup that you create has the exact same attributes as an existing
        ThingGroup, you will get a 200 success response. Requires permission to access the CreateThingGroup action.

        Args:
            thing_group_name: The thing group name to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingGroupsRequest | ThingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateThingGroupResponse],
            error_mapper=create_thing_group_error_mapper,
            request_options=request_options,
        )

    def delete_thing_group(
        self,
        thing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteThingGroupErrorBody]:
        """Deletes a thing group. Requires permission to access the DeleteThingGroup action.

        Args:
            thing_group_name: The name of the thing group to delete.
            expected_version: The expected version of the thing group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_thing_group_error_mapper,
            request_options=request_options,
        )

    def describe_thing_group(
        self, thing_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeThingGroupResponse, DescribeThingGroupErrorBody]:
        """Describe a thing group. Requires permission to access the DescribeThingGroup action.

        Args:
            thing_group_name: The name of the thing group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeThingGroupResponse],
            error_mapper=describe_thing_group_error_mapper,
            request_options=request_options,
        )

    def list_thing_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        parent_group: str | None = None,
        name_prefix_filter: str | None = None,
        recursive: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingGroupsResponse, ListThingGroupsErrorBody]:
        """List the thing groups in your account. Requires permission to access the ListThingGroups action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            parent_group: A filter that limits the results to those with the specified parent group.
            name_prefix_filter: A filter that limits the results to those with the specified name prefix.
            recursive: If true, return child groups as well.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-groups"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("parentGroup", parent_group),
                param[str | None]("namePrefixFilter", name_prefix_filter),
                param[bool | None]("recursive", recursive),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingGroupsResponse],
            error_mapper=list_thing_groups_error_mapper,
            request_options=request_options,
        )

    def list_thing_groups_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingGroupsForThingResponse, ListThingGroupsForThingErrorBody]:
        """List the thing groups to which the specified thing belongs. Requires permission to access the
        ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/thing-groups"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingGroupsForThingResponse],
            error_mapper=list_thing_groups_for_thing_error_mapper,
            request_options=request_options,
        )

    def list_things_in_thing_group(
        self,
        thing_group_name: str,
        *,
        recursive: bool | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsInThingGroupResponse, ListThingsInThingGroupErrorBody]:
        """Lists the things in the specified group. Requires permission to access the ListThingsInThingGroup action.

        Args:
            thing_group_name: The thing group name.
            recursive: When true, list things in this thing group and in all child groups as well.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-groups/{thingGroupName}/things"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            query_params=[
                param[bool | None]("recursive", recursive),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingsInThingGroupResponse],
            error_mapper=list_things_in_thing_group_error_mapper,
            request_options=request_options,
        )

    def remove_thing_from_thing_group(
        self,
        *,
        body: (
            ThingGroupsRemoveThingFromThingGroupRequest | ThingGroupsRemoveThingFromThingGroupRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveThingFromThingGroupErrorBody]:
        """Remove the specified thing from the specified group. You must specify either a thingGroupArn or a
        thingGroupName to identify the thing group and either a thingArn or a thingName to identify the thing to remove
        from the thing group. Requires permission to access the RemoveThingFromThingGroup action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/thing-groups/removeThingFromThingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ThingGroupsRemoveThingFromThingGroupRequest | ThingGroupsRemoveThingFromThingGroupRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_thing_from_thing_group_error_mapper,
            request_options=request_options,
        )

    def update_thing_group(
        self,
        thing_group_name: str,
        *,
        body: ThingGroupsRequestUpdateThingGroup | ThingGroupsRequestUpdateThingGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateThingGroupResponse, UpdateThingGroupErrorBody]:
        """Update a thing group. Requires permission to access the UpdateThingGroup action.

        Args:
            thing_group_name: The thing group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingGroupsRequestUpdateThingGroup | ThingGroupsRequestUpdateThingGroupDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateThingGroupResponse],
            error_mapper=update_thing_group_error_mapper,
            request_options=request_options,
        )

    def update_thing_groups_for_thing(
        self,
        *,
        body: (
            ThingGroupsUpdateThingGroupsForThingRequest | ThingGroupsUpdateThingGroupsForThingRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingGroupsForThingErrorBody]:
        """Updates the groups to which the thing belongs. Requires permission to access the UpdateThingGroupsForThing
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/thing-groups/updateThingGroupsForThing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ThingGroupsUpdateThingGroupsForThingRequest | ThingGroupsUpdateThingGroupsForThingRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_thing_groups_for_thing_error_mapper,
            request_options=request_options,
        )


class AsyncThingGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_thing_to_thing_group(
        self,
        *,
        body: ThingGroupsAddThingToThingGroupRequest | ThingGroupsAddThingToThingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddThingToThingGroupErrorBody]:
        """Adds a thing to a thing group. Requires permission to access the AddThingToThingGroup action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/thing-groups/addThingToThingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingGroupsAddThingToThingGroupRequest | ThingGroupsAddThingToThingGroupRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=add_thing_to_thing_group_error_mapper,
            request_options=request_options,
        )

    async def create_thing_group(
        self,
        thing_group_name: str,
        *,
        body: ThingGroupsRequest | ThingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateThingGroupResponse, CreateThingGroupErrorBody]:
        """Create a thing group. This is a control plane operation. See Authorization for information about authorizing
        control plane actions. If the ThingGroup that you create has the exact same attributes as an existing
        ThingGroup, you will get a 200 success response. Requires permission to access the CreateThingGroup action.

        Args:
            thing_group_name: The thing group name to create.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingGroupsRequest | ThingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateThingGroupResponse],
            error_mapper=create_thing_group_error_mapper,
            request_options=request_options,
        )

    async def delete_thing_group(
        self,
        thing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteThingGroupErrorBody]:
        """Deletes a thing group. Requires permission to access the DeleteThingGroup action.

        Args:
            thing_group_name: The name of the thing group to delete.
            expected_version: The expected version of the thing group to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_thing_group_error_mapper,
            request_options=request_options,
        )

    async def describe_thing_group(
        self, thing_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeThingGroupResponse, DescribeThingGroupErrorBody]:
        """Describe a thing group. Requires permission to access the DescribeThingGroup action.

        Args:
            thing_group_name: The name of the thing group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeThingGroupResponse],
            error_mapper=describe_thing_group_error_mapper,
            request_options=request_options,
        )

    async def list_thing_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        parent_group: str | None = None,
        name_prefix_filter: str | None = None,
        recursive: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingGroupsResponse, ListThingGroupsErrorBody]:
        """List the thing groups in your account. Requires permission to access the ListThingGroups action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            parent_group: A filter that limits the results to those with the specified parent group.
            name_prefix_filter: A filter that limits the results to those with the specified name prefix.
            recursive: If true, return child groups as well.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-groups"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("parentGroup", parent_group),
                param[str | None]("namePrefixFilter", name_prefix_filter),
                param[bool | None]("recursive", recursive),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingGroupsResponse],
            error_mapper=list_thing_groups_error_mapper,
            request_options=request_options,
        )

    async def list_thing_groups_for_thing(
        self,
        thing_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingGroupsForThingResponse, ListThingGroupsForThingErrorBody]:
        """List the thing groups to which the specified thing belongs. Requires permission to access the
        ListThingGroupsForThing action.

        Args:
            thing_name: The thing name.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/things/{thingName}/thing-groups"),
            path_params=[param[str]("thingName", thing_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingGroupsForThingResponse],
            error_mapper=list_thing_groups_for_thing_error_mapper,
            request_options=request_options,
        )

    async def list_things_in_thing_group(
        self,
        thing_group_name: str,
        *,
        recursive: bool | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsInThingGroupResponse, ListThingsInThingGroupErrorBody]:
        """Lists the things in the specified group. Requires permission to access the ListThingsInThingGroup action.

        Args:
            thing_group_name: The thing group name.
            recursive: When true, list things in this thing group and in all child groups as well.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return at one time.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/thing-groups/{thingGroupName}/things"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            query_params=[
                param[bool | None]("recursive", recursive),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingsInThingGroupResponse],
            error_mapper=list_things_in_thing_group_error_mapper,
            request_options=request_options,
        )

    async def remove_thing_from_thing_group(
        self,
        *,
        body: (
            ThingGroupsRemoveThingFromThingGroupRequest | ThingGroupsRemoveThingFromThingGroupRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveThingFromThingGroupErrorBody]:
        """Remove the specified thing from the specified group. You must specify either a thingGroupArn or a
        thingGroupName to identify the thing group and either a thingArn or a thingName to identify the thing to remove
        from the thing group. Requires permission to access the RemoveThingFromThingGroup action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/thing-groups/removeThingFromThingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ThingGroupsRemoveThingFromThingGroupRequest | ThingGroupsRemoveThingFromThingGroupRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_thing_from_thing_group_error_mapper,
            request_options=request_options,
        )

    async def update_thing_group(
        self,
        thing_group_name: str,
        *,
        body: ThingGroupsRequestUpdateThingGroup | ThingGroupsRequestUpdateThingGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateThingGroupResponse, UpdateThingGroupErrorBody]:
        """Update a thing group. Requires permission to access the UpdateThingGroup action.

        Args:
            thing_group_name: The thing group to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/thing-groups/{thingGroupName}"),
            path_params=[param[str]("thingGroupName", thing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ThingGroupsRequestUpdateThingGroup | ThingGroupsRequestUpdateThingGroupDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateThingGroupResponse],
            error_mapper=update_thing_group_error_mapper,
            request_options=request_options,
        )

    async def update_thing_groups_for_thing(
        self,
        *,
        body: (
            ThingGroupsUpdateThingGroupsForThingRequest | ThingGroupsUpdateThingGroupsForThingRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingGroupsForThingErrorBody]:
        """Updates the groups to which the thing belongs. Requires permission to access the UpdateThingGroupsForThing
        action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/thing-groups/updateThingGroupsForThing"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ThingGroupsUpdateThingGroupsForThingRequest | ThingGroupsUpdateThingGroupsForThingRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_thing_groups_for_thing_error_mapper,
            request_options=request_options,
        )
