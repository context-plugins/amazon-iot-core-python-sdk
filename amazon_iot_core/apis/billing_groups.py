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
from ..errors.add_thing_to_billing_group_error import (
    AddThingToBillingGroupErrorBody,
    add_thing_to_billing_group_error_mapper,
)
from ..errors.create_billing_group_error import CreateBillingGroupErrorBody, create_billing_group_error_mapper
from ..errors.delete_billing_group_error import DeleteBillingGroupErrorBody, delete_billing_group_error_mapper
from ..errors.describe_billing_group_error import DescribeBillingGroupErrorBody, describe_billing_group_error_mapper
from ..errors.list_billing_groups_error import ListBillingGroupsErrorBody, list_billing_groups_error_mapper
from ..errors.list_things_in_billing_group_error import (
    ListThingsInBillingGroupErrorBody,
    list_things_in_billing_group_error_mapper,
)
from ..errors.remove_thing_from_billing_group_error import (
    RemoveThingFromBillingGroupErrorBody,
    remove_thing_from_billing_group_error_mapper,
)
from ..errors.update_billing_group_error import UpdateBillingGroupErrorBody, update_billing_group_error_mapper
from ..models.billing_groups_add_thing_to_billing_group_request import (
    BillingGroupsAddThingToBillingGroupRequest,
    BillingGroupsAddThingToBillingGroupRequestDict,
)
from ..models.billing_groups_remove_thing_from_billing_group_request import (
    BillingGroupsRemoveThingFromBillingGroupRequest,
    BillingGroupsRemoveThingFromBillingGroupRequestDict,
)
from ..models.billing_groups_request import BillingGroupsRequest, BillingGroupsRequestDict
from ..models.billing_groups_request_update_billing_group import (
    BillingGroupsRequestUpdateBillingGroup,
    BillingGroupsRequestUpdateBillingGroupDict,
)
from ..models.create_billing_group_response import CreateBillingGroupResponse
from ..models.describe_billing_group_response import DescribeBillingGroupResponse
from ..models.list_billing_groups_response import ListBillingGroupsResponse
from ..models.list_things_in_billing_group_response import ListThingsInBillingGroupResponse
from ..models.update_billing_group_response import UpdateBillingGroupResponse
from ..server.server import Server


class BillingGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BillingGroupsWithRawResponse(client, server, auth)

    def add_thing_to_billing_group(
        self,
        *,
        body: BillingGroupsAddThingToBillingGroupRequest | BillingGroupsAddThingToBillingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds a thing to a billing group. Requires permission to access the AddThingToBillingGroup action.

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
        return unwrap(self._with_raw_response.add_thing_to_billing_group(body=body, request_options=request_options))

    def create_billing_group(
        self,
        billing_group_name: str,
        *,
        body: BillingGroupsRequest | BillingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateBillingGroupResponse:
        """Creates a billing group. If this call is made multiple times using the same billing group name and
        configuration, the call will succeed. If this call is made with the same billing group name but different
        configuration a ResourceAlreadyExistsException is thrown. Requires permission to access the CreateBillingGroup
        action.

        Args:
            billing_group_name: The name you wish to give to the billing group.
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
            self._with_raw_response.create_billing_group(billing_group_name, body=body, request_options=request_options)
        )

    def delete_billing_group(
        self,
        billing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the billing group. Requires permission to access the DeleteBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            expected_version: The expected version of the billing group. If the version of the billing group does not
                match the expected version specified in the request, the DeleteBillingGroup request is rejected with a
                VersionConflictException.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException VersionConflictException
                ``error`` is ``InvalidRequestException | VersionConflictException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_billing_group(
                billing_group_name, expected_version=expected_version, request_options=request_options
            ),
        )

    def describe_billing_group(
        self, billing_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeBillingGroupResponse:
        """Returns information about a billing group. Requires permission to access the DescribeBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_billing_group(billing_group_name, request_options=request_options)
        )

    def list_billing_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        name_prefix_filter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBillingGroupsResponse:
        """Lists the billing groups you have created. Requires permission to access the ListBillingGroups action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            name_prefix_filter: Limit the results to billing groups whose names have the given prefix.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_billing_groups(
                next_token=next_token,
                max_results=max_results,
                name_prefix_filter=name_prefix_filter,
                request_options=request_options,
            ),
        )

    def list_things_in_billing_group(
        self,
        billing_group_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListThingsInBillingGroupResponse:
        """Lists the things you have added to the given billing group. Requires permission to access the
        ListThingsInBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_things_in_billing_group(
                billing_group_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def remove_thing_from_billing_group(
        self,
        *,
        body: (
            BillingGroupsRemoveThingFromBillingGroupRequest | BillingGroupsRemoveThingFromBillingGroupRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the given thing from the billing group. Requires permission to access the RemoveThingFromBillingGroup
        action. This call is asynchronous. It might take several seconds for the detachment to propagate.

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
            self._with_raw_response.remove_thing_from_billing_group(body=body, request_options=request_options)
        )

    def update_billing_group(
        self,
        billing_group_name: str,
        *,
        body: BillingGroupsRequestUpdateBillingGroup | BillingGroupsRequestUpdateBillingGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateBillingGroupResponse:
        """Updates information about the billing group. Requires permission to access the UpdateBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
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
            self._with_raw_response.update_billing_group(billing_group_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> BillingGroupsWithRawResponse:
        return self._with_raw_response


class AsyncBillingGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBillingGroupsWithRawResponse(client, server, auth)

    async def add_thing_to_billing_group(
        self,
        *,
        body: BillingGroupsAddThingToBillingGroupRequest | BillingGroupsAddThingToBillingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds a thing to a billing group. Requires permission to access the AddThingToBillingGroup action.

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
            await self._with_raw_response.add_thing_to_billing_group(body=body, request_options=request_options)
        )

    async def create_billing_group(
        self,
        billing_group_name: str,
        *,
        body: BillingGroupsRequest | BillingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateBillingGroupResponse:
        """Creates a billing group. If this call is made multiple times using the same billing group name and
        configuration, the call will succeed. If this call is made with the same billing group name but different
        configuration a ResourceAlreadyExistsException is thrown. Requires permission to access the CreateBillingGroup
        action.

        Args:
            billing_group_name: The name you wish to give to the billing group.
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
            await self._with_raw_response.create_billing_group(
                billing_group_name, body=body, request_options=request_options
            ),
        )

    async def delete_billing_group(
        self,
        billing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the billing group. Requires permission to access the DeleteBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            expected_version: The expected version of the billing group. If the version of the billing group does not
                match the expected version specified in the request, the DeleteBillingGroup request is rejected with a
                VersionConflictException.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException VersionConflictException
                ``error`` is ``InvalidRequestException | VersionConflictException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_billing_group(
                billing_group_name, expected_version=expected_version, request_options=request_options
            ),
        )

    async def describe_billing_group(
        self, billing_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeBillingGroupResponse:
        """Returns information about a billing group. Requires permission to access the DescribeBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_billing_group(billing_group_name, request_options=request_options)
        )

    async def list_billing_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        name_prefix_filter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBillingGroupsResponse:
        """Lists the billing groups you have created. Requires permission to access the ListBillingGroups action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            name_prefix_filter: Limit the results to billing groups whose names have the given prefix.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_billing_groups(
                next_token=next_token,
                max_results=max_results,
                name_prefix_filter=name_prefix_filter,
                request_options=request_options,
            ),
        )

    async def list_things_in_billing_group(
        self,
        billing_group_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListThingsInBillingGroupResponse:
        """Lists the things you have added to the given billing group. Requires permission to access the
        ListThingsInBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalFailureException InvalidRequestException; ThrottlingException ResourceNotFoundException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | InternalFailureException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_things_in_billing_group(
                billing_group_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def remove_thing_from_billing_group(
        self,
        *,
        body: (
            BillingGroupsRemoveThingFromBillingGroupRequest | BillingGroupsRemoveThingFromBillingGroupRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the given thing from the billing group. Requires permission to access the RemoveThingFromBillingGroup
        action. This call is asynchronous. It might take several seconds for the detachment to propagate.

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
            await self._with_raw_response.remove_thing_from_billing_group(body=body, request_options=request_options)
        )

    async def update_billing_group(
        self,
        billing_group_name: str,
        *,
        body: BillingGroupsRequestUpdateBillingGroup | BillingGroupsRequestUpdateBillingGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateBillingGroupResponse:
        """Updates information about the billing group. Requires permission to access the UpdateBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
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
            await self._with_raw_response.update_billing_group(
                billing_group_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncBillingGroupsWithRawResponse:
        return self._with_raw_response


class BillingGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_thing_to_billing_group(
        self,
        *,
        body: BillingGroupsAddThingToBillingGroupRequest | BillingGroupsAddThingToBillingGroupRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddThingToBillingGroupErrorBody]:
        """Adds a thing to a billing group. Requires permission to access the AddThingToBillingGroup action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/billing-groups/addThingToBillingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                BillingGroupsAddThingToBillingGroupRequest | BillingGroupsAddThingToBillingGroupRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=add_thing_to_billing_group_error_mapper,
            request_options=request_options,
        )

    def create_billing_group(
        self,
        billing_group_name: str,
        *,
        body: BillingGroupsRequest | BillingGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBillingGroupResponse, CreateBillingGroupErrorBody]:
        """Creates a billing group. If this call is made multiple times using the same billing group name and
        configuration, the call will succeed. If this call is made with the same billing group name but different
        configuration a ResourceAlreadyExistsException is thrown. Requires permission to access the CreateBillingGroup
        action.

        Args:
            billing_group_name: The name you wish to give to the billing group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/billing-groups/{billingGroupName}"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BillingGroupsRequest | BillingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateBillingGroupResponse],
            error_mapper=create_billing_group_error_mapper,
            request_options=request_options,
        )

    def delete_billing_group(
        self,
        billing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteBillingGroupErrorBody]:
        """Deletes the billing group. Requires permission to access the DeleteBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            expected_version: The expected version of the billing group. If the version of the billing group does not
                match the expected version specified in the request, the DeleteBillingGroup request is rejected with a
                VersionConflictException.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/billing-groups/{billingGroupName}"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_billing_group_error_mapper,
            request_options=request_options,
        )

    def describe_billing_group(
        self, billing_group_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeBillingGroupResponse, DescribeBillingGroupErrorBody]:
        """Returns information about a billing group. Requires permission to access the DescribeBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/billing-groups/{billingGroupName}"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeBillingGroupResponse],
            error_mapper=describe_billing_group_error_mapper,
            request_options=request_options,
        )

    def list_billing_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        name_prefix_filter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBillingGroupsResponse, ListBillingGroupsErrorBody]:
        """Lists the billing groups you have created. Requires permission to access the ListBillingGroups action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            name_prefix_filter: Limit the results to billing groups whose names have the given prefix.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/billing-groups"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("namePrefixFilter", name_prefix_filter),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBillingGroupsResponse],
            error_mapper=list_billing_groups_error_mapper,
            request_options=request_options,
        )

    def list_things_in_billing_group(
        self,
        billing_group_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsInBillingGroupResponse, ListThingsInBillingGroupErrorBody]:
        """Lists the things you have added to the given billing group. Requires permission to access the
        ListThingsInBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/billing-groups/{billingGroupName}/things"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListThingsInBillingGroupResponse],
            error_mapper=list_things_in_billing_group_error_mapper,
            request_options=request_options,
        )

    def remove_thing_from_billing_group(
        self,
        *,
        body: (
            BillingGroupsRemoveThingFromBillingGroupRequest | BillingGroupsRemoveThingFromBillingGroupRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveThingFromBillingGroupErrorBody]:
        """Removes the given thing from the billing group. Requires permission to access the RemoveThingFromBillingGroup
        action. This call is asynchronous. It might take several seconds for the detachment to propagate.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/billing-groups/removeThingFromBillingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    BillingGroupsRemoveThingFromBillingGroupRequest
                    | BillingGroupsRemoveThingFromBillingGroupRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_thing_from_billing_group_error_mapper,
            request_options=request_options,
        )

    def update_billing_group(
        self,
        billing_group_name: str,
        *,
        body: BillingGroupsRequestUpdateBillingGroup | BillingGroupsRequestUpdateBillingGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBillingGroupResponse, UpdateBillingGroupErrorBody]:
        """Updates information about the billing group. Requires permission to access the UpdateBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/billing-groups/{billingGroupName}"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BillingGroupsRequestUpdateBillingGroup | BillingGroupsRequestUpdateBillingGroupDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateBillingGroupResponse],
            error_mapper=update_billing_group_error_mapper,
            request_options=request_options,
        )


class AsyncBillingGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_thing_to_billing_group(
        self,
        *,
        body: BillingGroupsAddThingToBillingGroupRequest | BillingGroupsAddThingToBillingGroupRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddThingToBillingGroupErrorBody]:
        """Adds a thing to a billing group. Requires permission to access the AddThingToBillingGroup action.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/billing-groups/addThingToBillingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                BillingGroupsAddThingToBillingGroupRequest | BillingGroupsAddThingToBillingGroupRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=add_thing_to_billing_group_error_mapper,
            request_options=request_options,
        )

    async def create_billing_group(
        self,
        billing_group_name: str,
        *,
        body: BillingGroupsRequest | BillingGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateBillingGroupResponse, CreateBillingGroupErrorBody]:
        """Creates a billing group. If this call is made multiple times using the same billing group name and
        configuration, the call will succeed. If this call is made with the same billing group name but different
        configuration a ResourceAlreadyExistsException is thrown. Requires permission to access the CreateBillingGroup
        action.

        Args:
            billing_group_name: The name you wish to give to the billing group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/billing-groups/{billingGroupName}"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BillingGroupsRequest | BillingGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateBillingGroupResponse],
            error_mapper=create_billing_group_error_mapper,
            request_options=request_options,
        )

    async def delete_billing_group(
        self,
        billing_group_name: str,
        *,
        expected_version: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteBillingGroupErrorBody]:
        """Deletes the billing group. Requires permission to access the DeleteBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            expected_version: The expected version of the billing group. If the version of the billing group does not
                match the expected version specified in the request, the DeleteBillingGroup request is rejected with a
                VersionConflictException.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/billing-groups/{billingGroupName}"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            query_params=[param[int | None]("expectedVersion", expected_version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_billing_group_error_mapper,
            request_options=request_options,
        )

    async def describe_billing_group(
        self, billing_group_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeBillingGroupResponse, DescribeBillingGroupErrorBody]:
        """Returns information about a billing group. Requires permission to access the DescribeBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/billing-groups/{billingGroupName}"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeBillingGroupResponse],
            error_mapper=describe_billing_group_error_mapper,
            request_options=request_options,
        )

    async def list_billing_groups(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        name_prefix_filter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBillingGroupsResponse, ListBillingGroupsErrorBody]:
        """Lists the billing groups you have created. Requires permission to access the ListBillingGroups action.

        Args:
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            name_prefix_filter: Limit the results to billing groups whose names have the given prefix.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/billing-groups"),
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("namePrefixFilter", name_prefix_filter),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBillingGroupsResponse],
            error_mapper=list_billing_groups_error_mapper,
            request_options=request_options,
        )

    async def list_things_in_billing_group(
        self,
        billing_group_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListThingsInBillingGroupResponse, ListThingsInBillingGroupErrorBody]:
        """Lists the things you have added to the given billing group. Requires permission to access the
        ListThingsInBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            next_token: To retrieve the next set of results, the nextToken value from a previous response; otherwise
                null to receive the first set of results.
            max_results: The maximum number of results to return per request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/billing-groups/{billingGroupName}/things"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListThingsInBillingGroupResponse],
            error_mapper=list_things_in_billing_group_error_mapper,
            request_options=request_options,
        )

    async def remove_thing_from_billing_group(
        self,
        *,
        body: (
            BillingGroupsRemoveThingFromBillingGroupRequest | BillingGroupsRemoveThingFromBillingGroupRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveThingFromBillingGroupErrorBody]:
        """Removes the given thing from the billing group. Requires permission to access the RemoveThingFromBillingGroup
        action. This call is asynchronous. It might take several seconds for the detachment to propagate.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/billing-groups/removeThingFromBillingGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    BillingGroupsRemoveThingFromBillingGroupRequest
                    | BillingGroupsRemoveThingFromBillingGroupRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_thing_from_billing_group_error_mapper,
            request_options=request_options,
        )

    async def update_billing_group(
        self,
        billing_group_name: str,
        *,
        body: BillingGroupsRequestUpdateBillingGroup | BillingGroupsRequestUpdateBillingGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateBillingGroupResponse, UpdateBillingGroupErrorBody]:
        """Updates information about the billing group. Requires permission to access the UpdateBillingGroup action.

        Args:
            billing_group_name: The name of the billing group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/billing-groups/{billingGroupName}"),
            path_params=[param[str]("billingGroupName", billing_group_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BillingGroupsRequestUpdateBillingGroup | BillingGroupsRequestUpdateBillingGroupDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateBillingGroupResponse],
            error_mapper=update_billing_group_error_mapper,
            request_options=request_options,
        )
